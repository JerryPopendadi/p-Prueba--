/**
 * THE FACES · CRM · Diagnóstico de SOLO LECTURA
 *
 * Qué hace: cuenta filas, estados, emails vacíos y duplicados, y revisa
 * APP_Cache, APP_SourceStatus y la pestaña de temporadas (gid 101).
 * Qué NO hace: no escribe, no borra y no cambia nada en la hoja.
 * No muestra nombres, emails ni teléfonos: solo cifras y nombres de columnas.
 *
 * Uso: script.google.com → Nuevo proyecto (independiente, NO dentro del CRM)
 * → pegar este archivo → poner el ID de la hoja abajo → Ejecutar diagnosticoCRM
 * → Ver → Registros → copiar todo el texto y pegarlo en el chat.
 */

const DIAG_SPREADSHEET_ID = 'PEGAR_AQUI_EL_ID_DE_LA_HOJA';
const DIAG_CONTACT_SHEET = 'Контакты';
const DIAG_PARTNER_STATUS = 'Потенциальный партнёр';
const DIAG_SEASONS_GID = 101;

function diagnosticoCRM() {
  const ss = SpreadsheetApp.openById(DIAG_SPREADSHEET_ID);
  const out = { fecha: new Date().toISOString(), pestañas: [], contactos: null, appCache: null, sourceStatus: null, temporadas: null };

  ss.getSheets().forEach(function (sh) {
    out.pestañas.push({
      nombre: sh.getName(), gid: sh.getSheetId(),
      ultimaFila: sh.getLastRow(), ultimaColumna: sh.getLastColumn(), filasMax: sh.getMaxRows(),
      filtro: sh.getFilter() ? 'sí' : 'no'
    });
  });

  out.contactos = diagContactos_(ss.getSheetByName(DIAG_CONTACT_SHEET));
  out.appCache = diagHojaTecnica_(ss.getSheetByName('APP_Cache'));
  out.sourceStatus = diagHojaTecnica_(ss.getSheetByName('APP_SourceStatus'), true);
  const temp = ss.getSheets().filter(function (s) { return s.getSheetId() === DIAG_SEASONS_GID; })[0];
  out.temporadas = diagTemporadas_(temp);

  Logger.log(JSON.stringify(out, null, 1));
}

function diagNorm_(v) {
  return String(v == null ? '' : v).replace(/ /g, ' ').replace(/ё/g, 'е').replace(/Ё/g, 'Е')
    .replace(/\s+/g, ' ').trim().toLowerCase();
}

function diagFindCol_(headers, re) {
  for (let i = 0; i < headers.length; i++) if (re.test(String(headers[i]))) return i;
  return -1;
}

function diagMask_(s) {
  return String(s)
    .replace(/[\w.+-]+@[\w-]+\.[\w.-]+/g, '<email>')
    .replace(/\+?\d[\d\s().-]{7,}\d/g, '<tel>')
    .slice(0, 300);
}

function diagContactos_(sh) {
  if (!sh) return 'NO EXISTE la pestaña ' + DIAG_CONTACT_SHEET;
  const values = sh.getDataRange().getValues();
  const headers = values[0].map(String);
  const rows = values.slice(1);
  const col = {
    email: diagFindCol_(headers, /e-?mail|почт/i),
    estado: diagFindCol_(headers, /статус|status|этап/i),
    empresa: diagFindCol_(headers, /компан|company|организ|бизнес/i),
    nombre: diagFindCol_(headers, /имя|фио|name|контакт/i),
    tel: diagFindCol_(headers, /тел|phone|whats|моб/i),
    id: diagFindCol_(headers, /^id$|^ид|lead.?id/i)
  };
  const noVacias = rows.filter(function (r) { return r.some(function (c) { return String(c).trim() !== ''; }); });
  const partnerNorm = diagNorm_(DIAG_PARTNER_STATUS);
  const estados = {};
  let partnerExacto = 0, partnerNormalizado = 0, sinEmail = 0, sinEmailConEmpresa = 0;
  const emails = {}, claves = {};
  noVacias.forEach(function (r, i) {
    const st = col.estado >= 0 ? r[col.estado] : '';
    estados[String(st)] = (estados[String(st)] || 0) + 1;
    if (String(st) === DIAG_PARTNER_STATUS) partnerExacto++;
    if (diagNorm_(st) === partnerNorm) partnerNormalizado++;
    const em = col.email >= 0 ? diagNorm_(r[col.email]) : '';
    if (!em) { sinEmail++; if (col.empresa >= 0 && String(r[col.empresa]).trim()) sinEmailConEmpresa++; }
    emails[em] = (emails[em] || 0) + 1;
    const tel = col.tel >= 0 ? String(r[col.tel]).replace(/\D/g, '') : '';
    const k = em || (tel.length >= 7 ? 'tel:' + tel : '') ||
      ((col.empresa >= 0 ? diagNorm_(r[col.empresa]) : '') + '|' + (col.nombre >= 0 ? diagNorm_(r[col.nombre]) : '')) || ('fila:' + i);
    claves[k] = (claves[k] || 0) + 1;
  });
  let ocultasUsuario = 0, ocultasFiltro = 0;
  for (let f = 2; f <= sh.getLastRow(); f++) {
    if (sh.isRowHiddenByUser(f)) ocultasUsuario++;
    if (sh.isRowHiddenByFilter(f)) ocultasFiltro++;
  }
  return {
    columnas: headers, columnasDetectadas: col,
    filasConDatos: noVacias.length, filasVaciasEntreMedias: rows.length - noVacias.length,
    estados: estados,
    potencialesExacto: partnerExacto, potencialesNormalizado: partnerNormalizado,
    sinEmail: sinEmail, sinEmailPeroConEmpresa: sinEmailConEmpresa,
    unicosSiSeDeduplicaSoloPorEmail: Object.keys(emails).length,
    unicosConClaveCompleta: Object.keys(claves).length,
    filasOcultasAMano: ocultasUsuario, filasOcultasPorFiltro: ocultasFiltro
  };
}

function diagHojaTecnica_(sh, mostrarFilas) {
  if (!sh) return 'no existe';
  const v = sh.getDataRange().getValues();
  const res = { columnas: v[0].map(String), filas: v.length - 1 };
  const tam = v.slice(1).map(function (r) { return r.map(String).join('').length; });
  res.tamañoMayorCelda = Math.max.apply(null, [0].concat(v.slice(1).map(function (r) {
    return Math.max.apply(null, r.map(function (c) { return String(c).length; }));
  })));
  res.tamañoTotalTexto = tam.reduce(function (a, b) { return a + b; }, 0);
  if (mostrarFilas) res.contenido = v.slice(1, 40).map(function (r) {
    return r.map(function (c) { return c instanceof Date ? c.toISOString() : diagMask_(c); });
  });
  return res;
}

function diagTemporadas_(sh) {
  if (!sh) return 'no hay pestaña con gid ' + DIAG_SEASONS_GID;
  const rng = sh.getDataRange();
  const v = rng.getValues(), f = rng.getFormulas(), d = rng.getDisplayValues();
  const errores = {}, ejemplosFormula = [];
  let fechasReales = 0, fechasComoTexto = 0;
  for (let i = 0; i < v.length; i++) for (let j = 0; j < v[i].length; j++) {
    const shown = d[i][j];
    if (/^#(REF!|N\/A|VALUE!|ERROR!|DIV\/0!|NAME\?|NUM!|NULL!)/.test(shown)) {
      errores[shown] = (errores[shown] || 0) + 1;
      if (ejemplosFormula.length < 15) ejemplosFormula.push({ celda: sh.getRange(i + 1, j + 1).getA1Notation(), formula: f[i][j], muestra: shown });
    }
    if (v[i][j] instanceof Date) fechasReales++;
    else if (/^\d{1,2}[./-]\d{1,2}[./-]\d{2,4}$/.test(String(v[i][j]).trim())) fechasComoTexto++;
  }
  const formulasFila2 = (f[1] || []).map(function (x, j) { return x ? { col: j + 1, formula: x } : null; }).filter(Boolean);
  return {
    nombre: sh.getName(), filas: v.length, columnas: v[0].map(String),
    celdasConError: errores, ejemplosDeError: ejemplosFormula,
    fechasReales: fechasReales, fechasEscritasComoTexto: fechasComoTexto,
    formulasPrimeraFilaDeDatos: formulasFila2
  };
}
