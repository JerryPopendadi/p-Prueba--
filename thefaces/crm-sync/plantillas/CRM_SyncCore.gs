/**
 * THE FACES · CRM · Núcleo de sincronización (PLANTILLA)
 *
 * Se integra en el proyecto Apps Script del CRM cuando hayamos visto su código:
 * hay que conectar estos nombres con las funciones y columnas que ya existen.
 * No escribe en la hoja de contactos ni en ninguna fuente: solo lee.
 * Guarda la caché en CacheService y las fechas de sincronización en
 * PropertiesService (nada de esto cambia las pestañas).
 */

const CRM_CFG = {
  contactSheet: 'Контакты',
  partnerStatus: 'Потенциальный партнёр',
  cacheKey: 'crm_snapshot_v2',   // subir la versión invalida la caché antigua
  cacheTtlSec: 300,
  chunkSize: 90000               // CacheService admite ~100 KB por clave
};

/* ---------- 1. Leer TODAS las filas, sin límites fijos ---------- */
function CRM_readAllRows_(sheetName) {
  const sh = SpreadsheetApp.getActive().getSheetByName(sheetName);
  if (!sh) throw new Error('Нет листа: ' + sheetName);
  const values = sh.getDataRange().getValues();
  const headers = values.shift().map(function (h) { return String(h).trim(); });
  const rows = [];
  values.forEach(function (r, i) {
    if (!r.some(function (c) { return String(c).trim() !== ''; })) return; // fila vacía
    const o = { _row: i + 2 };
    // Las fechas se pasan a texto: google.script.run devuelve null si la respuesta lleva objetos Date
    headers.forEach(function (h, j) { o[h || ('col' + (j + 1))] = r[j] instanceof Date ? r[j].toISOString() : r[j]; });
    rows.push(o);
  });
  return { headers: headers, rows: rows };
}

/* ---------- 2. Normalizar y deduplicar sin perder empresas sin email ---------- */
function CRM_norm_(v) {
  return String(v == null ? '' : v).replace(/ /g, ' ').replace(/ё/g, 'е').replace(/Ё/g, 'Е')
    .replace(/\s+/g, ' ').trim().toLowerCase();
}

/** cols: nombres reales de columnas, p. ej. {email:'Email', phone:'Телефон', company:'Компания', name:'Имя', id:'ID'} */
function CRM_dedupKey_(rec, cols) {
  if (cols.id && String(rec[cols.id]).trim()) return 'id:' + String(rec[cols.id]).trim();
  const email = CRM_norm_(rec[cols.email]);
  if (email) return 'em:' + email;
  const tel = String(rec[cols.phone] || '').replace(/\D/g, '');
  if (tel.length >= 7) return 'tel:' + tel;
  const cn = CRM_norm_(rec[cols.company]) + '|' + CRM_norm_(rec[cols.name]);
  if (cn !== '|') return 'cn:' + cn;
  return 'row:' + rec._row; // nunca se descarta una fila por no tener datos de contacto
}

function CRM_dedupe_(rows, cols) {
  const seen = {}, out = [];
  rows.forEach(function (r) {
    const k = CRM_dedupKey_(r, cols);
    if (seen[k]) { seen[k]._dups = (seen[k]._dups || 0) + 1; return; } // se marca, no se borra
    seen[k] = r; out.push(r);
  });
  return out;
}

/* ---------- 3. Contadores calculados desde los datos ---------- */
function CRM_counters_(rows, statusCol) {
  const target = CRM_norm_(CRM_CFG.partnerStatus);
  const byStatus = {};
  let partners = 0;
  rows.forEach(function (r) {
    const s = String(r[statusCol] || '').trim() || 'Без статуса';
    byStatus[s] = (byStatus[s] || 0) + 1;
    if (CRM_norm_(r[statusCol]) === target) partners++;
  });
  return { total: rows.length, partners: partners, byStatus: byStatus };
}

/* ---------- 4. Caché troceada ---------- */
function CRM_cachePut_(obj) {
  const cache = CacheService.getScriptCache();
  const s = JSON.stringify(obj), parts = {};
  const n = Math.ceil(s.length / CRM_CFG.chunkSize);
  for (let i = 0; i < n; i++) parts[CRM_CFG.cacheKey + '_' + i] = s.substr(i * CRM_CFG.chunkSize, CRM_CFG.chunkSize);
  parts[CRM_CFG.cacheKey + '_n'] = String(n);
  cache.putAll(parts, CRM_CFG.cacheTtlSec);
}

function CRM_cacheGet_() {
  const cache = CacheService.getScriptCache();
  const n = Number(cache.get(CRM_CFG.cacheKey + '_n') || 0);
  if (!n) return null;
  const keys = [];
  for (let i = 0; i < n; i++) keys.push(CRM_CFG.cacheKey + '_' + i);
  const got = cache.getAll(keys);
  if (Object.keys(got).length !== n) return null; // falta un trozo: se recalcula
  return JSON.parse(keys.map(function (k) { return got[k]; }).join(''));
}

function CRM_cacheClear_() {
  const cache = CacheService.getScriptCache();
  const n = Number(cache.get(CRM_CFG.cacheKey + '_n') || 0);
  const keys = [CRM_CFG.cacheKey + '_n'];
  for (let i = 0; i < n; i++) keys.push(CRM_CFG.cacheKey + '_' + i);
  cache.removeAll(keys);
}

/* ---------- 5. Estado de cada fuente: fecha real del último éxito ---------- */
function CRM_markSource_(source, ok, err) {
  const p = PropertiesService.getScriptProperties();
  const now = new Date().toISOString();
  p.setProperty('src_' + source + '_lastTry', now);
  if (ok) { p.setProperty('src_' + source + '_lastOk', now); p.deleteProperty('src_' + source + '_err'); }
  else p.setProperty('src_' + source + '_err', String(err || 'Ошибка').slice(0, 500));
}

function CRM_sourceStatus(sources) {
  const p = PropertiesService.getScriptProperties();
  return (sources || ['sheets', 'gmail']).map(function (s) {
    return { source: s, lastOk: p.getProperty('src_' + s + '_lastOk'), lastTry: p.getProperty('src_' + s + '_lastTry'), error: p.getProperty('src_' + s + '_err') };
  });
}

/* ---------- 6. Gmail: comprobar la autorización sin cambiar nada ---------- */
function CRM_checkGmail() {
  try {
    const info = ScriptApp.getAuthorizationInfo(ScriptApp.AuthMode.FULL);
    if (info.getAuthorizationStatus() === ScriptApp.AuthorizationStatus.REQUIRED) {
      CRM_markSource_('gmail', false, 'Нужна повторная авторизация');
      return { ok: false, needAuth: true, url: info.getAuthorizationUrl() };
    }
    GmailApp.getInboxUnreadCount(); // lectura mínima
    CRM_markSource_('gmail', true);
    return { ok: true };
  } catch (e) {
    CRM_markSource_('gmail', false, e.message);
    return { ok: false, error: e.message };
  }
}

/* ---------- 7. Botón «Обновить»: forzar la recarga ---------- */
function CRM_forceRefresh() {
  CRM_cacheClear_();
  return CRM_getSnapshot(true);
}

/** Punto de entrada para la pantalla. Adaptar cols a las columnas reales. */
function CRM_getSnapshot(force) {
  if (!force) { const c = CRM_cacheGet_(); if (c) return c; }
  const cols = { id: '', email: 'Email', phone: 'Телефон', company: 'Компания', name: 'Имя', status: 'Статус' };
  try {
    const data = CRM_readAllRows_(CRM_CFG.contactSheet);
    const rows = CRM_dedupe_(data.rows, cols);
    const snap = { rows: rows, counters: CRM_counters_(rows, cols.status), rawRows: data.rows.length, builtAt: new Date().toISOString() };
    CRM_markSource_('sheets', true);
    snap.sources = CRM_sourceStatus();
    CRM_cachePut_(snap);
    return snap;
  } catch (e) {
    CRM_markSource_('sheets', false, e.message);
    throw e;
  }
}
