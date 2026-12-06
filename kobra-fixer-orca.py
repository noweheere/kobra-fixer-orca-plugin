# /// script
# requires-python = ">=3.12"
# dependencies = []
#
# [tool.orcaslicer.plugin]
# name = "Kobra 3 Max Fixer Tab"
# description = "Prüft Kobra-3-Max-G-Code und überträgt korrigierte Kopien per LAN."
# author = "noweheere"
# version = "0.3.0"
# ///

import base64
import http.client
import ipaddress
import json
import os
import re
import shutil
import threading
import uuid
import zipfile
from pathlib import Path
from urllib.parse import quote, urlsplit

import orca

CHUNK = 512 * 1024
MAX_UPLOAD = 4 * 1024**3 - 1
export_lock = threading.Lock()
HTML = "<!doctype html>\n<html lang=\"de\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>Kobra-Fixer für Orca</title>\n<style>:root {\n  color-scheme: light;\n  --bg: #f0f4f7;\n  --paper: #ffffff;\n  --ink: #172531;\n  --muted: #435667;\n  --line: #c3d0db;\n  --accent: #006a62;\n  --accent-hover: #00534d;\n  --focus: #155fc0;\n  background: var(--bg) !important;\n  color: var(--ink) !important;\n  font: 16px/1.5 system-ui, sans-serif;\n}\nhtml body { margin: 0 !important; background: var(--bg) !important; color: var(--ink) !important; }\nmain { width: min(57rem, 100%); box-sizing: border-box; margin: auto; padding: 1.25rem clamp(1rem, 4vw, 2rem) 2rem; }\nheader { margin-bottom: 1rem; }\nmain h1, main h2, main h3 { color: var(--ink) !important; line-height: 1.25; }\nmain h1 { margin: 0 0 .4rem; font-size: clamp(1.7rem, 4vw, 2.35rem); }\nmain h2 { font-size: 1.13rem; margin: 0 0 .65rem; }\nmain h3 { font-size: 1rem; margin: 0 0 .35rem; }\nmain p, main small, main figcaption { color: var(--muted) !important; margin: .35rem 0; }\nmain section { color: var(--ink) !important; background: var(--paper) !important; border: 1px solid var(--line); border-radius: .75rem; padding: 1rem; margin: 0 0 .85rem; }\nmain label, main summary, main strong, main output, main li { color: var(--ink) !important; }\nmain input, main textarea { font: inherit; color: var(--ink) !important; background: var(--paper) !important; border: 1px solid var(--line); border-radius: .4rem; padding: .38rem .48rem; box-sizing: border-box; max-width: 100%; }\nmain input[type=file] { display: block; width: min(28rem, 100%); }\nmain textarea { display: block; width: 100%; }\nmain button, main input::file-selector-button { font: inherit; font-weight: 650; color: var(--ink) !important; background: #e8eff4 !important; border: 1px solid var(--line) !important; border-radius: .4rem; padding: .38rem .65rem; cursor: pointer; }\nmain button.primary { color: white !important; background: var(--accent) !important; border-color: var(--accent) !important; }\nmain button.primary:hover:not(:disabled) { background: var(--accent-hover) !important; }\nmain button:disabled, main input:disabled { opacity: 1 !important; color: #536574 !important; background: #edf1f4 !important; border-color: #d3dde5 !important; cursor: default; }\nmain :focus-visible { outline: 3px solid var(--focus) !important; outline-offset: 2px; }\nmain output { display: block; margin-top: .5rem; overflow-wrap: anywhere; }\nmain output:empty { display: none; }\nmain button + button { margin-left: .25rem; }\nmain ul { margin: .3rem 0 .65rem; padding-left: 1.25rem; }\nmain li, main code { overflow-wrap: anywhere; }\nmain code { color: #233d50 !important; background: #edf3f7 !important; border-radius: .2rem; padding: .08rem .2rem; }\nmain figure { margin: .8rem 0; }\nmain figure img { display: block; width: 230px; max-width: 100%; height: auto; border: 1px solid var(--line); border-radius: .45rem; background: #e8eff4; }\nmain figcaption { font-size: .86rem; }\nmain details { margin-top: .75rem; }\nmain summary { font-weight: 650; cursor: pointer; }\nmain fieldset { margin-top: .65rem; padding: .7rem; border: 1px solid var(--line); border-radius: .4rem; }\nmain fieldset label { display: block; margin-top: .55rem; }\nmain .actions { display: flex; flex-wrap: wrap; align-items: center; gap: .45rem; margin-top: .6rem; }\nmain .actions button { margin: 0; }\nmain .findings { border-left: .25rem solid var(--accent); background: #f3f8f8; padding: .65rem .8rem; margin: .8rem 0; border-radius: .25rem; }\nmain [hidden] { display: none !important; }\n\nmain progress { width: min(100%, 28rem); height: .75rem; accent-color: var(--accent); margin: .4rem 0; }\nmain select { font: inherit; color: var(--ink) !important; background: var(--paper) !important; border: 1px solid var(--line); border-radius: .4rem; padding: .35rem; }</style>\n</head>\n<body>\n<main>\n<header>\n<h1>Kobra-Fixer</h1>\n<p>G-Code für den Anycubic Kobra 3 Max prüfen, reparieren und in den Druckerspeicher übertragen.</p>\n</header>\n<section aria-labelledby=\"jobTitle\">\n<h2 id=\"jobTitle\">Druckdatei prüfen</h2>\n<div class=\"actions\"><button id=\"recentExport\" type=\"button\" class=\"primary\">Geslicte Platte aus Orca wählen</button></div>\n<output id=\"recentState\" aria-live=\"polite\"></output>\n<progress id=\"recentProgress\" max=\"100\" aria-label=\"Orca-Übernahme\" hidden></progress>\n<p><label for=\"file\">Oder vorhandenen G-Code öffnen</label></p>\n<input id=\"file\" type=\"file\" accept=\".gcode\">\n<output id=\"status\" aria-live=\"polite\">Wähle die geslicte Platte oder eine Datei.</output>\n<progress id=\"scanProgress\" max=\"100\" aria-label=\"Dateiprüfung\" hidden></progress>\n<figure id=\"filePreview\" hidden><img id=\"filePreviewImage\" alt=\"Druckvorschau\"><figcaption id=\"filePreviewCaption\"></figcaption></figure>\n<div id=\"report\" class=\"findings\" hidden>\n<h2 id=\"reportTitle\">Prüfergebnis</h2>\n<h3>Inkompatible Metadaten</h3><ul id=\"changes\"></ul>\n<h3>Rinkhals-Ergänzungen</h3><ul id=\"rinkhalsChanges\"></ul>\n</div>\n<div class=\"actions\">\n<button id=\"fix\" class=\"primary\" disabled>Datei fixen</button>\n<button id=\"save\" disabled>Korrigierte Kopie speichern</button>\n<button id=\"saveZip\" disabled>G-Code und Begleitdateien als ZIP</button>\n</div>\n<output id=\"zipStatus\" aria-live=\"polite\"></output>\n<progress id=\"zipProgress\" max=\"100\" aria-label=\"ZIP-Erstellung\" hidden></progress>\n<details><summary>Orca-Paket, Vorschau und ACE</summary>\n<fieldset id=\"accessories\" disabled>\n<label for=\"preview\">Druckvorschau (optional)</label><input id=\"preview\" type=\"file\" accept=\"image/*\">\n<label for=\"orcaArchive\">Passendes Orca-Paket (.gcode.3mf, optional)</label><input id=\"orcaArchive\" type=\"file\" accept=\".3mf\" aria-describedby=\"archiveStatus\">\n<output id=\"archiveStatus\" aria-live=\"polite\"></output>\n<label for=\"top\">Draufsicht der Platte (optional)</label><input id=\"top\" type=\"file\" accept=\"image/*\">\n<label for=\"plate\">Plattennummer für Orca-Paket und Objektliste</label><input id=\"plate\" type=\"number\" min=\"1\" step=\"1\" value=\"1\">\n<label for=\"mappingFile\">ACE-Zuordnung (.acm oder .json)</label><input id=\"mappingFile\" type=\"file\" accept=\".acm,.json\">\n<button id=\"draftMapping\" type=\"button\" disabled>Werkzeuge und Farben aus G-Code übernehmen</button>\n<label for=\"mappingText\">ACE-Zuordnung als JSON (optional)</label>\n<textarea id=\"mappingText\" rows=\"5\" spellcheck=\"false\" aria-describedby=\"mappingHelp\"></textarea>\n<p id=\"mappingHelp\">Je Werkzeug: paint_index (T-Nummer), ams_index (Spulenplatz, ab 0), material_type, paint_color und ams_color. Spulenplatz und Spulenfarbe am ACE prüfen.</p>\n</fieldset></details>\n</section>\n<section aria-labelledby=\"uploadTitle\">\n<h2 id=\"uploadTitle\">An den Drucker senden</h2>\n<p>Der Fixer erkennt Moonraker oder Anycubic LAN am gewählten Drucker. Ein Upload speichert die Datei. Druckstart erfolgt separat am Drucker.</p>\n<label for=\"printerHost\">Druckeradresse (private IPv4)</label>\n<div class=\"actions\">\n<input id=\"printerHost\" type=\"text\" inputmode=\"decimal\" autocomplete=\"off\" placeholder=\"z. B. 192.168.1.50\" aria-describedby=\"printerDetection\">\n<button id=\"detectPrinter\" type=\"button\">Aus Orca übernehmen</button>\n</div>\n<output id=\"printerDetection\" aria-live=\"polite\"></output>\n<label for=\"firmwareMode\">Reparaturmodus</label>\n<select id=\"firmwareMode\">\n<option value=\"auto\" selected>Automatisch</option>\n<option value=\"stock\">Original-Firmware</option>\n<option value=\"moonraker\">Rinkhals / Moonraker</option>\n</select>\n<div class=\"actions\"><button id=\"upload\" class=\"primary\" disabled>In den Druckerspeicher hochladen</button></div>\n<div id=\"uploadConfirm\" hidden>\n<p id=\"uploadPrompt\"></p>\n<div class=\"actions\"><button id=\"uploadYes\" class=\"primary\">Upload bestätigen</button><button id=\"uploadNo\">Abbrechen</button></div>\n</div>\n<output id=\"uploadStatus\" aria-live=\"polite\"></output>\n<progress id=\"uploadProgress\" max=\"100\" aria-label=\"Drucker-Upload\" hidden></progress>\n</section>\n</main>\n<script id=\"filter\">\nconst encoder = new TextEncoder();\nconst decoder = new TextDecoder('utf-8', {ignoreBOM:true});\nconst rejected = new Set(['filament_adaptive_volumetric_speed', 'filament_adhesiveness_category',\n  'filament_change_length', 'filament_change_length_nc', 'filament_colour_type']);\nconst interested = /^;[ \\t]*(?:HEADER_BLOCK_(?:START|END)|THUMBNAIL_BLOCK_(?:START|END)|thumbnail (?:begin|end)|generated by|Original slicer:|filament\\b|filament_|bed_temperature_formula\\b|printable_area\\b|printer_model\\b|exclude_object:|model_instances:|source_info:|referenced_tools\\b|processed by MmuAcePatcher)/;\n\nasync function* fileLines(file) {\n  let offset = 0, pending = new Uint8Array();\n  for await (const chunk of file.stream()) {\n    if (chunk.includes(0)) throw Error('Binärdatei erkannt. Bitte exportierten G-Code auswählen.');\n    const bytes = pending.length ? new Uint8Array(pending.length + chunk.length) : chunk;\n    if (pending.length) { bytes.set(pending); bytes.set(chunk, pending.length); }\n    let start = 0, end;\n    while ((end = bytes.indexOf(10, start)) !== -1) {\n      yield {bytes:bytes.subarray(start, end + 1), start:offset + start, end:offset + end + 1};\n      start = end + 1;\n    }\n    pending = bytes.subarray(start);\n    if (pending.length > 8 * 1024 * 1024) throw Error('Eine G-Code-Zeile ist länger als 8 MiB.');\n    offset += start;\n  }\n  if (pending.length) yield {bytes:pending, start:offset, end:offset + pending.length};\n}\n\nasync function inspect(file, active = () => true, update = () => {}) {\n  if (!file.size || !/\\.gcode$/i.test(file.name)) throw Error('Bitte eine exportierte .gcode-Datei wählen.');\n  const signature = new Uint8Array(await file.slice(0, 3).arrayBuffer());\n  if (signature[0] === 80 && signature[1] === 75) throw Error('3MF-/ZIP-Archive werden nicht unterstützt.');\n  const bom = signature[0] === 239 && signature[1] === 187 && signature[2] === 191 ? 3 : 0;\n  const fields = new Map(), edits = [], removed = new Map(), objects = new Set(), starts = new Set();\n  const tools = new Set(), thumbnails = [], outlines = new Map();\n  let headerEnd, headerStart, firstThumbBlock, lastThumbBlock, thumbnail, aceMarker, gcode = false;\n  let newline = '\\n', row = 0;\n  for await (const line of fileLines(file)) {\n    if (++row % 100000 === 0) {\n      if (!active()) throw Error('Prüfung abgebrochen.');\n      update(Math.floor(line.start * 100 / file.size));\n      await new Promise(resolve => setTimeout(resolve, 0));\n    }\n    let prefix = line.start === 0 ? bom : 0;\n    while (line.bytes[prefix] === 32 || line.bytes[prefix] === 9) prefix++;\n    const bytes = line.bytes.subarray(prefix);\n    const first = bytes[0];\n    if (first === 71 || first === 77) gcode = true;\n    if (![59, 69, 84].includes(first)) continue;\n    const head = decoder.decode(bytes.subarray(0, 96));\n    if (first === 59 && !thumbnail && !interested.test(head)) continue;\n    if (first === 69 && !/^EXCLUDE_OBJECT_(DEFINE|START) /.test(head)) continue;\n    if (first === 84 && !/^T\\d+(?:\\s|;|$)/.test(head)) continue;\n    const full = decoder.decode(bytes);\n    const text = full.replace(/\\r?\\n$/, '');\n    const eol = full.slice(text.length);\n    const record = {start:line.start + prefix, end:line.end, text, eol, row};\n    if (text === '; HEADER_BLOCK_START' && (line.start === 0 || aceMarker?.end === line.start)) { headerStart = record; newline = eol || newline; }\n    if (text === '; HEADER_BLOCK_END' && headerStart && !headerEnd) headerEnd = record;\n    if (text === '; THUMBNAIL_BLOCK_START') firstThumbBlock ??= record;\n    if (text === '; THUMBNAIL_BLOCK_END') lastThumbBlock = record;\n    const thumbStart = /^; thumbnail begin (\\d+x\\d+) (\\d+)( top)?$/.exec(text);\n    if (thumbStart) {\n      thumbnail = {size:thumbStart[1], length:Number(thumbStart[2]), top:!!thumbStart[3], data:[], chars:0, start:record.start};\n      continue;\n    }\n    if (thumbnail) {\n      if (text === '; thumbnail end') {\n        thumbnail.end = record.end;\n        if (thumbnail.chars === thumbnail.length) thumbnails.push(thumbnail);\n        thumbnail = null;\n        continue;\n      }\n      const base64 = /^; ([\\w+/=]+)$/.exec(text);\n      if (base64 && thumbnail.chars + base64[1].length <= 4 * 1024 * 1024) {\n        thumbnail.data.push(base64[1]); thumbnail.chars += base64[1].length;\n        continue;\n      }\n      thumbnail = null;\n    }\n    const object = /^EXCLUDE_OBJECT_(DEFINE|START) NAME=(\"[^\"]+\"|[^\\s;]+)/.exec(text);\n    if (object) {\n      const name = object[2].replace(/^\"|\"$/g, '');\n      (object[1] === 'DEFINE' ? objects : starts).add(name);\n      const polygon = object[1] === 'DEFINE' && /\\bPOLYGON=(\\[.*\\])(?:\\s*;.*)?$/.exec(text);\n      if (polygon) {\n        try {\n          const points = JSON.parse(polygon[1]);\n          if (points.length >= 3 && points.every(point => Array.isArray(point) &&\n              point.length === 2 && point.every(Number.isFinite))) outlines.set(name, points);\n        } catch { /* Optional outlines can be supplied as an image. */ }\n      }\n    }\n    const tool = /^T(\\d+)(?:\\s|;|$)/.exec(text);\n    if (tool && Number.isSafeInteger(Number(tool[1]))) tools.add(Number(tool[1]));\n    if (text === '; processed by MmuAcePatcher') aceMarker = record;\n    const field = /^;[ \\t]*([^:=]+?)[ \\t]*([:=])[ \\t]*(.*)$/.exec(text);\n    const key = field && field[1].trim();\n    if (key && (rejected.has(key) || key === 'bed_temperature_formula' && field[3].trim() === 'by_first_filament') && field[2] === '=') {\n      edits.push({...record, start:line.start === 0 ? bom : line.start, value:''});\n      if (!removed.has(key)) removed.set(key, {count:0, examples:[]});\n      const entry = removed.get(key);\n      entry.count++;\n      if (entry.examples.length < 10) entry.examples.push({line:row, text});\n      continue;\n    }\n    const id = /^; generated by /.test(text) ? 'slicer' : key ? key + field[2] : '';\n    if (id) {\n      if (!fields.has(id)) fields.set(id, []);\n      fields.get(id).push({...record, value:field ? field[3] : text});\n    }\n  }\n  if (!gcode) throw Error('Keine Druckbefehle gefunden.');\n  const models = fields.get('printer_model=') || [];\n  if (models.some(record => !/^(?:Anycubic )?Kobra 3 Max$/i.test(record.value.trim()))) {\n    throw Error('Die Datei nennt ein anderes Druckermodell.');\n  }\n  return {file, fields, edits, removed, objects, starts, tools:[...tools].sort((a,b) => a-b),\n    thumbnails, outlines, headerStart, headerEnd, firstThumbBlock, lastThumbBlock, aceMarker, newline, bom};\n}\n\nfunction assemble(data, options = {}) {\n  const {file, fields, headerEnd, newline, tools} = data;\n  const edits = [...data.edits], fixes = [], insertions = new Map(), missingHeader = [];\n  if (options.stockOnly) {\n    if (options.previewOnly) return {fixes};\n    const fragments = [];\n    let offset = 0;\n    for (const edit of edits) {\n      fragments.push(file.slice(offset, edit.start));\n      offset = edit.end;\n    }\n    fragments.push(file.slice(offset));\n    return {blob:edits.length ? new Blob(fragments) : file, fixes, sidecars:new Map(), changed:edits.length > 0};\n  }\n  const records = key => fields.get(key) || [];\n  const unique = key => records(key).length === 1 ? records(key)[0] : undefined;\n  const withinHeader = key => records(key).filter(r => headerEnd && r.start < headerEnd.start);\n  const write = (record, text) => {\n    if (text !== record.text) edits.push({...record, value:text + record.eol});\n  };\n  const insert = (offset, text) => insertions.set(offset, (insertions.get(offset) || '') + text);\n  const putHeader = (key, value) => {\n    const [first, ...duplicates] = withinHeader(key + ':');\n    const text = `; ${key}: ${value}`;\n    if (first) write(first, text);\n    else missingHeader.push(text);\n    for (const duplicate of duplicates) edits.push({...duplicate, value:''});\n    return !first || first.text !== text || duplicates.length > 0;\n  };\n  const slicer = unique('slicer');\n  const generated = slicer && /^; generated by OrcaMCP (\\d+\\.\\d+\\.\\d+)\\S*( on .+)$/.exec(slicer.text);\n  if (generated) {\n    const provenance = records('Original slicer:').length ? '' : newline + '; Original slicer: ' + slicer.text.slice(2);\n    write(slicer, `; generated by OrcaSlicer ${generated[1]}${generated[2]}${provenance}`);\n    fixes.push('Slicer-Kennung für Rinkhals normalisiert.');\n  }\n  const names = [...data.objects];\n  const objectsValid = names.length && [...data.starts].every(name => data.objects.has(name));\n  if (headerEnd && objectsValid) {\n    const enabled = putHeader('exclude_object', 1);\n    const count = putHeader('model_instances', names.length);\n    if (enabled || count) fixes.push(`Objektausschluss für ${names.length} Objekte eingetragen.`);\n    if (options.top && names.length > 1) {\n      const original = unique('Original slicer:');\n      const software = (original ? '; ' + original.value : slicer?.text)?.match(/^; generated by (.+?) on /)?.[1];\n      if (!software) throw Error('Für source_info fehlt die Slicer-Kennung.');\n      const info = {models:names.map(name => ({file_source:0,mo_file_id:-1,name,referrer_source:-1})),\n        models_from:0,plate_index:options.plate,slice_paras_process:1,\n        software_version:software.replace(/^OrcaMCP /, 'OrcaSlicer ')};\n      if (putHeader('source_info', JSON.stringify(info))) fixes.push('Objektliste für das Druckerdisplay eingetragen.');\n    }\n  }\n  const usage = unique('filament used [mm]=');\n  const lengths = usage?.value.split(',').map(x => x.trim());\n  if (headerEnd && withinHeader('filament:').length === 1 && withinHeader('filament:')[0].value.trim() === '1' &&\n      lengths?.every(x => /^\\d+(?:\\.\\d+)?$/.test(x))) {\n    const used = lengths.flatMap((x,i) => Number(x) > 0 ? [i] : []);\n    if (used.length === 1) {\n      for (const key of ['filament_density', 'filament_diameter']) {\n        const [record] = withinHeader(key + ':');\n        const values = record?.value.split(',').map(x => x.trim());\n        if (values?.length > 1 && values.length === lengths.length && values.every(x => /^\\d+(?:\\.\\d+)?$/.test(x))) {\n          write(record, `; ${key}: ${values[used[0]]}`);\n          fixes.push(`${key} aus Filamentslot ${used[0] + 1} übernommen.`);\n        }\n      }\n    }\n  }\n  const material = unique('filament_type=');\n  const materials = material?.value.split(';').map(x => x.trim());\n  if (materials?.length > 1 && tools.length && materials[tools[0]] &&\n      tools.every(tool => materials[tool] === materials[tools[0]])) {\n    write(material, `; filament_type = ${materials[tools[0]]}`);\n    fixes.push(`Materialanzeige auf ${materials[tools[0]]} gesetzt.`);\n  }\n  if (missingHeader.length) insert(headerEnd.start, missingHeader.join(newline) + newline);\n\n  function addImage(image, size, top = false) {\n    if (!image) return;\n    const existing = data.thumbnails.find(item => item.size === size && item.top === top);\n    if (existing) {\n      if (top && options.archive && existing.data.join('') !== image.base64) {\n        edits.push({start:existing.start, end:existing.end, value:[\n          `; thumbnail begin ${size} ${image.base64.length} top`,\n          ...image.base64.match(/.{1,78}/g).map(line => '; ' + line), '; thumbnail end', ''\n        ].join(newline)});\n        fixes.push('Vorhandene Draufsicht durch das Orca-Original ersetzt.');\n      }\n      return;\n    }\n    const anchor = (top ? data.lastThumbBlock : data.firstThumbBlock)?.[top ? 'end' : 'start'] ?? headerEnd?.end;\n    if (anchor === undefined) throw Error('Kein Header- oder Thumbnail-Block für die Vorschau gefunden.');\n    const base64 = image.base64;\n    const lines = base64.match(/.{1,78}/g).map(line => '; ' + line);\n    insert(anchor, [ '', '; THUMBNAIL_BLOCK_START', `; thumbnail begin ${size} ${base64.length}${top ? ' top' : ''}`,\n      ...lines, '; thumbnail end', '; THUMBNAIL_BLOCK_END', '' ].join(newline));\n    fixes.push(`PNG-Vorschau ${size}${top ? ' top' : ''} eingebettet.`);\n  }\n  addImage(options.preview, '230x110');\n  addImage(options.top, '512x512', true);\n\n  const sidecars = new Map();\n  if (tools.length > 1 || options.mapping) {\n    const reference = `; referenced_tools = ${tools.join(',')}`;\n    const [first, ...duplicates] = records('referenced_tools=');\n    if (first) write(first, reference);\n    else insert(file.size, newline + reference + newline);\n    for (const record of duplicates) edits.push({...record, value:''});\n    if (!first || first.text !== reference || duplicates.length) {\n      fixes.push(`Verwendete Werkzeuge eingetragen: ${tools.map(tool => 'T' + tool).join(', ')}.`);\n    }\n  }\n  if (options.mapping) {\n    if (!data.aceMarker) {\n      // The printer's historical ACE exports put the marker before the Orca header.\n      const offset = data.bom;\n      insert(offset, '; processed by MmuAcePatcher' + newline);\n    }\n    sidecars.set('.acm', new Blob([JSON.stringify({use_ams:true,ams_box_mapping:options.mapping}, null, 2) + '\\n'],\n      {type:'application/json'}));\n    fixes.push('ACE-Zuordnung und referenzierte Werkzeuge eingetragen.');\n  }\n  for (const [size, image] of [['230x110', options.preview], ['32x32', options.small], ['512x512', options.top]]) {\n    if (image) sidecars.set(size, image.blob);\n  }\n  if (options.previewOnly) return {fixes};\n  for (const [offset, value] of insertions) edits.push({start:offset, end:offset, value});\n  if (!edits.length) return {blob:file, fixes, sidecars, changed:false};\n  edits.sort((a,b) => a.start - b.start || a.end - b.end);\n  const parts = [];\n  let cursor = 0;\n  for (const edit of edits) {\n    if (edit.start < cursor) throw Error('Überlappende Änderungen in der Datei.');\n    if (edit.start > cursor) parts.push(file.slice(cursor, edit.start));\n    if (edit.value) parts.push(encoder.encode(edit.value));\n    cursor = edit.end;\n  }\n  parts.push(file.slice(cursor));\n  return {blob:new Blob(parts, {type:'application/octet-stream'}), fixes, sidecars, changed:true};\n}\n\nfunction aceMapping(data, input) {\n  const requested = JSON.parse(input);\n  const list = Array.isArray(requested) ? requested : requested?.ams_box_mapping;\n  if (!Array.isArray(list) || !data.tools.length || list.length !== data.tools.length ||\n      new Set(list.map(item => item?.paint_index)).size !== list.length ||\n      new Set(list.map(item => item?.ams_index)).size !== list.length) {\n    throw Error('Jedes tatsächlich verwendete Werkzeug braucht genau einen eigenen ACE-Spulenplatz.');\n  }\n  const materials = data.fields.get('filament_type=')?.[0]?.value.split(';').map(x => x.trim());\n  const colour = value => {\n    if (Array.isArray(value) && value.length === 3 &&\n        value.every(channel => Number.isInteger(channel) && channel >= 0 && channel <= 255)) return value;\n    if (typeof value === 'string' && /^(?:#)?[\\da-f]{6}$/i.test(value)) {\n      return value.replace(/^#/, '').match(/../g).map(channel => parseInt(channel, 16));\n    }\n  };\n  return data.tools.map(tool => {\n    const item = list.find(entry => entry?.paint_index === tool);\n    const paint = colour(item?.paint_color), spool = colour(item?.ams_color);\n    if (!item || !Number.isSafeInteger(item.ams_index) || item.ams_index < 0 ||\n        typeof item.material_type !== 'string' || !item.material_type.trim() ||\n        !paint || !spool) {\n      throw Error(`ACE-Zuordnung für T${tool} unvollständig oder ungültig.`);\n    }\n    const expected = materials?.length === 1 ? materials[0] : materials?.[tool];\n    if (expected && expected.toUpperCase() !== item.material_type.trim().toUpperCase()) {\n      throw Error(`Material der ACE-Zuordnung passt für T${tool} nicht zur Datei.`);\n    }\n    return {paint_index:tool, paint_color:paint,\n      material_type:item.material_type.trim(), ams_index:item.ams_index,\n      ams_color:spool};\n  });\n}\nasync function renderPng(source, width, height) {\n  const bitmap = await createImageBitmap(source);\n  try {\n    const canvas = document.createElement('canvas');\n    canvas.width = width; canvas.height = height;\n    const context = canvas.getContext('2d');\n    const scale = Math.min(width / bitmap.width, height / bitmap.height);\n    const w = bitmap.width * scale, h = bitmap.height * scale;\n    context.drawImage(bitmap, (width - w) / 2, (height - h) / 2, w, h);\n    const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/png'));\n    if (!blob) throw Error('PNG konnte nicht erstellt werden.');\n    return await pngPayload(blob);\n  } finally { bitmap.close(); }\n}\n\nfunction embeddedImage(thumbnail) {\n  return new Blob([Uint8Array.from(atob(thumbnail.data.join('')), c => c.charCodeAt(0))], {type:'image/png'});\n}\n\nfunction outlinePreview(data) {\n  if (data.objects.size < 2 || data.outlines.size !== data.objects.size ||\n      [...data.starts].some(name => !data.objects.has(name))) return;\n  const canvas = document.createElement('canvas');\n  canvas.width = canvas.height = 512;\n  const context = canvas.getContext('2d');\n  const bed = data.fields.get('printable_area=')?.[0]?.value;\n  const bedPoints = bed?.split(',').map(point => point.trim().split('x').map(Number));\n  let minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;\n  const bounds = bedPoints?.length >= 3 && bedPoints.every(p => p.length === 2 && p.every(Number.isFinite))\n    ? [bedPoints] : [...data.outlines.values()];\n  for (const points of bounds) for (const [x,y] of points) {\n    minX = Math.min(minX,x); minY = Math.min(minY,y); maxX = Math.max(maxX,x); maxY = Math.max(maxY,y);\n  }\n  const span = Math.max(maxX - minX,maxY - minY);\n  if (!(span > 0) || !Number.isFinite(span)) return;\n  // Match a top view: positive Y points up and the bed is centered.\n  const scale = 492 / span;\n  const centerX = (minX + maxX) / 2, centerY = (minY + maxY) / 2;\n  for (const points of data.outlines.values()) {\n    context.beginPath();\n    points.forEach(([x,y],i) => {\n      const px = 256 + (x - centerX) * scale, py = 256 - (y - centerY) * scale;\n      if (i === 0) context.moveTo(px,py);\n      else context.lineTo(px,py);\n    });\n    context.closePath();\n    context.fillStyle = '#d5d9de';\n    context.fill();\n    context.strokeStyle = '#404751';\n    context.lineWidth = 2;\n    context.stroke();\n  }\n  return new Promise(resolve => canvas.toBlob(resolve,'image/png'));\n}\n\nfunction suggestedMapping(data) {\n  const materials = data.fields.get('filament_type=')?.[0]?.value.split(';');\n  const colors = data.fields.get('filament_colour=')?.[0]?.value.split(';');\n  return data.tools.map(tool => ({\n    paint_index:tool, ams_index:null, material_type:materials?.[tool] ?? (materials?.length === 1 ? materials[0] : ''),\n    paint_color:colors?.[tool] ?? '', ams_color:''\n  }));\n}\n\nasync function imageOptions(data, preview, top, archive, stockOnly) {\n  const standard = data.thumbnails.filter(image => !image.top).sort((a,b) => {\n    const area = ({size}) => size.split('x').map(Number).reduce((x,y) => x*y);\n    return area(b) - area(a);\n  });\n  const builtIn = standard.find(image => image.size === '230x110') || standard[0];\n  const builtInTop = data.thumbnails.find(image => image.top && image.size === '512x512');\n  const previewSource = builtIn?.size === '230x110' ? embeddedImage(builtIn) : preview || (builtIn && embeddedImage(builtIn));\n  if (stockOnly) return {preview:previewSource && await renderPng(previewSource,230,110)};\n  const automatic = !archive && !builtInTop && !top ? await outlinePreview(data) : null;\n  const topSource = archive?.image || (builtInTop ? embeddedImage(builtInTop) : top || automatic);\n  const [large, small, topImage] = await Promise.all([\n    previewSource && renderPng(previewSource,230,110),\n    previewSource && renderPng(previewSource,32,32),\n    topSource && (archive?.width === 512 && archive.height === 512\n      ? pngPayload(topSource) : renderPng(topSource,512,512))\n  ]);\n  return {preview:large, small, top:topImage, schematic:!!automatic};\n}\n\nconst crcTable = Uint32Array.from({length:256}, (_, index) => {\n  let bits = index;\n  for (let i = 0; i < 8; i++) bits = (bits >>> 1) ^ (bits & 1 ? 0xedb88320 : 0);\n  return bits >>> 0;\n});\n\nasync function zipFiles(entries, update = () => {}) {\n  const size = entries.reduce((sum, [,blob]) => sum + blob.size, 0);\n  let processed = 0;\n  const local = [], central = [];\n  let offset = 0, centralSize = 0;\n  for (const [name, blob] of entries) {\n    const path = encoder.encode(name);\n    if (offset + blob.size + 76 + 2 * path.length >= 0xffffffff) throw Error('Das ZIP-Paket ist zu groß. Bitte die Dateien einzeln speichern.');\n    let crc = 0xffffffff;\n    for await (const chunk of blob.stream()) {\n      for (const byte of chunk) crc = (crc >>> 8) ^ crcTable[(crc ^ byte) & 255];\n      processed += chunk.length;\n      update(Math.floor(processed * 100 / size));\n    }\n    crc = (crc ^ 0xffffffff) >>> 0;\n    const header = new Uint8Array(30 + path.length), directory = new Uint8Array(46 + path.length);\n    const h = new DataView(header.buffer), d = new DataView(directory.buffer);\n    h.setUint32(0,0x04034b50,true); d.setUint32(0,0x02014b50,true);\n    h.setUint16(4,20,true); d.setUint16(4,20,true); d.setUint16(6,20,true);\n    h.setUint16(6,0x800,true); d.setUint16(8,0x800,true);\n    h.setUint16(12,33,true); d.setUint16(14,33,true);\n    h.setUint32(14,crc,true); d.setUint32(16,crc,true);\n    h.setUint32(18,blob.size,true); h.setUint32(22,blob.size,true);\n    d.setUint32(20,blob.size,true); d.setUint32(24,blob.size,true);\n    h.setUint16(26,path.length,true); d.setUint16(28,path.length,true);\n    d.setUint32(42,offset,true);\n    header.set(path,30); directory.set(path,46);\n    local.push(header,blob); central.push(directory);\n    offset += header.length + blob.size; centralSize += directory.length;\n  }\n  if (offset + centralSize + 22 >= 0xffffffff) throw Error('Das ZIP-Paket ist zu groß.');\n  const end = new DataView(new ArrayBuffer(22));\n  end.setUint32(0,0x06054b50,true);\n  end.setUint16(8,entries.length,true); end.setUint16(10,entries.length,true);\n  end.setUint32(12,centralSize,true); end.setUint32(16,offset,true);\n  return new Blob([...local,...central,end.buffer], {type:'application/zip'});\n}\n\n\n\nasync function orcaTopFromArchive(file, plate) {\n  const fail = message => Error('Orca-Paket: ' + message);\n  const read = async (start, length) => {\n    if (start < 0 || length < 0 || start + length > file.size) throw fail('ZIP-Daten liegen außerhalb der Datei.');\n    return new DataView(await file.slice(start, start + length).arrayBuffer());\n  };\n  if (file.size < 22) throw fail('Keine gültige ZIP-Datei.');\n  const tailOffset = Math.max(0, file.size - 65557);\n  const tail = await read(tailOffset, file.size - tailOffset);\n  let eocd = tail.byteLength - 22;\n  while (eocd >= 0 && (tail.getUint32(eocd, true) !== 0x06054b50 ||\n      eocd + 22 + tail.getUint16(eocd + 20, true) !== tail.byteLength)) eocd--;\n  if (eocd < 0) throw fail('ZIP-Verzeichnis fehlt.');\n  const entries = tail.getUint16(eocd + 10, true);\n  const size = tail.getUint32(eocd + 12, true), offset = tail.getUint32(eocd + 16, true);\n  if (tail.getUint16(eocd + 4, true) || tail.getUint16(eocd + 6, true) ||\n      tail.getUint16(eocd + 8, true) !== entries || entries === 65535 ||\n      size > 16 * 1024 * 1024 || offset + size > tailOffset + eocd) {\n    throw fail('Dieses ZIP-Format wird für die Vorschau nicht unterstützt.');\n  }\n  const directory = await read(offset, size);\n  const wanted = `metadata/top_${plate}.png`;\n  const available = new Set();\n  for (let cursor = 0, index = 0; index < entries; index++) {\n    if (cursor + 46 > size || directory.getUint32(cursor, true) !== 0x02014b50) throw fail('ZIP-Verzeichnis beschädigt.');\n    const length = directory.getUint16(cursor + 28, true);\n    const next = cursor + 46 + length + directory.getUint16(cursor + 30, true) + directory.getUint16(cursor + 32, true);\n    if (next > size) throw fail('ZIP-Eintrag beschädigt.');\n    const name = decoder.decode(new Uint8Array(directory.buffer, cursor + 46, length)).toLowerCase();\n    const availablePlate = /^metadata\\/top_(\\d+)\\.png$/.exec(name);\n    if (availablePlate) available.add(Number(availablePlate[1]));\n    if (name === wanted) {\n      const flags = directory.getUint16(cursor + 8, true), method = directory.getUint16(cursor + 10, true);\n      const packed = directory.getUint32(cursor + 20, true), unpacked = directory.getUint32(cursor + 24, true);\n      const maximum = 3 * 1024 * 1024;\n      if (flags & 1 || ![0, 8].includes(method) || !packed || !unpacked || packed > maximum || unpacked > maximum) {\n        throw fail('Das Vorschaubild verwendet ein nicht unterstütztes ZIP-Format.');\n      }\n      const localOffset = directory.getUint32(cursor + 42, true);\n      const local = await read(localOffset, 30);\n      if (local.getUint32(0, true) !== 0x04034b50) throw fail('ZIP-Dateikopf beschädigt.');\n      const start = localOffset + 30 + local.getUint16(26, true) + local.getUint16(28, true);\n      if (start + packed > offset) throw fail('ZIP-Bilddaten sind unvollständig.');\n      let stream = file.slice(start, start + packed).stream();\n      if (method === 8) stream = stream.pipeThrough(new DecompressionStream('deflate-raw'));\n      const chunks = [];\n      let actual = 0, crc = 0xffffffff;\n      for await (const chunk of stream) {\n        actual += chunk.length;\n        if (actual > unpacked) throw fail('Vorschaubild größer als im ZIP angegeben.');\n        for (const byte of chunk) crc = (crc >>> 8) ^ crcTable[(crc ^ byte) & 255];\n        chunks.push(chunk);\n      }\n      if (actual !== unpacked || ((crc ^ 0xffffffff) >>> 0) !== directory.getUint32(cursor + 16, true)) {\n        throw fail('Prüfsumme der Draufsicht stimmt nicht.');\n      }\n      const image = new Blob(chunks, {type:'image/png'});\n      const png = new DataView(await image.slice(0, 24).arrayBuffer());\n      if (png.byteLength < 24 || png.getUint32(0) !== 0x89504e47 || png.getUint32(4) !== 0x0d0a1a0a ||\n          png.getUint32(12) !== 0x49484452) throw fail('Draufsicht ist kein PNG.');\n      return {image, width:png.getUint32(16), height:png.getUint32(20)};\n    }\n    cursor = next;\n  }\n  const choices = [...available].sort((a,b) => a-b).join(', ');\n  throw fail(`Keine Draufsicht für Platte ${plate} gefunden.${choices ? ' Vorhanden für Platte ' + choices + '.' : ''}`);\n}\n\nasync function pngPayload(blob) {\n  const bytes = new Uint8Array(await blob.arrayBuffer());\n  let binary = '';\n  for (let i = 0; i < bytes.length; i += 8192) binary += String.fromCharCode(...bytes.subarray(i, i + 8192));\n  return {blob, base64:btoa(binary)};\n}\n</script>\n<script>\n(() => {\n  const get = id => document.getElementById(id);\n  const file = get('file'), status = get('status'), save = get('save'), changes = get('changes');\n  const upload = get('upload'), uploadStatus = get('uploadStatus'), report = get('report');\n  const saveZip = get('saveZip'), accessories = get('accessories'), preview = get('preview'), top = get('top');\n  const plate = get('plate'), mappingFile = get('mappingFile'), mappingText = get('mappingText');\n  const fix = get('fix'), reportTitle = get('reportTitle');\n  const draft = get('draftMapping');\n  const rinkhalsChanges = get('rinkhalsChanges'), archiveFile = get('orcaArchive'), archiveStatus = get('archiveStatus');\n  const embedded = typeof window.orca?.postMessage === 'function';\n  const maxUpload = 4 * 1024 ** 3 - 1;\n  const host = get('printerHost'), uploadConfirm = get('uploadConfirm');\n  const detectionStatus = get('printerDetection'), detectButton = get('detectPrinter');\n  const firmware = get('firmwareMode');\n  const uploadProgress = get('uploadProgress');\n  let savedHost = '', manualHost = false, lookup, networkMode = 'unknown', probeTicket = 0;\n  let progressLabel = '';\n  let progressValue;\n\n  function updateProgress(widget, percent) {\n    widget.hidden = false;\n    if (percent == null) widget.removeAttribute('value');\n    else widget.value = percent;\n  }\n  function showUploadProgress(label, percent) {\n    if (label === progressLabel && percent === progressValue) return;\n    progressLabel = label;\n    progressValue = percent;\n    updateProgress(uploadProgress, percent);\n    uploadStatus.textContent = percent == null ? label + ' …' : `${label} · ${percent} %`;\n  }\n\n  function fixMode() {\n    return firmware.value === 'moonraker' || firmware.value === 'auto' && networkMode === 'moonraker'\n      ? 'moonraker' : 'stock';\n  }\n  try { savedHost = localStorage.getItem('kobra-fixer-printer') || ''; } catch {}\n  host.value = savedHost;\n  let bridgeSequence = 0;\n  const replies = new Map();\n  if (embedded) window.orca.onMessage(message => {\n    const reply = replies.get(message?.id);\n    if (!reply) return;\n    if (message.progress) { reply.progress?.(message.progress); return; }\n    replies.delete(message.id);\n    clearTimeout(reply.timer);\n    if (message.error) reply.reject(Error(message.error));\n    else reply.resolve(message.result);\n  });\n  function orcaRequest(type, fields = {}, timeout = 30000, progress) {\n    const id = ++bridgeSequence;\n    return new Promise((resolve, reject) => {\n      const timer = setTimeout(() => {\n        replies.delete(id);\n        reject(Error('Orca hat nicht geantwortet.'));\n      }, timeout);\n      replies.set(id, {resolve, reject, timer, progress});\n      window.orca.postMessage({id, type, ...fields});\n    });\n  }\n  async function sendWithOrca(job, printer, mode) {\n    const token = await orcaRequest('begin', {name:job.name, size:job.blob.size, printer, mode});\n    try {\n      showUploadProgress('Orca übernimmt die Datei', 0);\n      for (let offset = 0; offset < job.blob.size; offset += 512 * 1024) {\n        const slice = job.blob.slice(offset, offset + 512 * 1024);\n        const {base64} = await pngPayload(slice);\n        const count = await orcaRequest('chunk', {token, bytes:base64});\n        if (count !== offset + slice.size) throw Error('Orca hat den Dateiabschnitt nicht bestätigt.');\n        showUploadProgress('Orca übernimmt die Datei', Math.floor(count * 100 / job.blob.size));\n      }\n      return await orcaRequest('finish', {token}, 600000, ({stage, percent}) => {\n        const labels = {detect:'Verbindung und Firmware werden geprüft', transfer:'Datei wird an den Drucker übertragen',\n          response:'Warte auf die Antwort des Druckers', verify:'Dateiname und Größe werden bei Moonraker geprüft'};\n        showUploadProgress(labels[stage] || 'Upload läuft', percent);\n      });\n    } catch (error) {\n      void orcaRequest('cancel', {token}).catch(() => {});\n      throw error;\n    }\n  }\n\n\n  let previewUrl, capturedTop, confirmation;\n  let inspected, result, plan, ticket = 0, revision = 0, sending = false, packing = false;\n\n  function showFilePreview(image, caption = '') {\n    const figure = get('filePreview'), tag = get('filePreviewImage');\n    if (previewUrl) URL.revokeObjectURL(previewUrl);\n    previewUrl = image ? URL.createObjectURL(image) : undefined;\n    if (previewUrl) tag.src = previewUrl;\n    else tag.removeAttribute('src');\n    get('filePreviewCaption').textContent = caption;\n    figure.hidden = !previewUrl;\n  }\n\n  function refresh() {\n    const ready = result;\n    fix.disabled = !(plan && !result && !sending);\n    save.disabled = !ready;\n    saveZip.disabled = !(ready && result.sidecars.size && !packing);\n    upload.disabled = !(embedded && ready && ['moonraker','stock'].includes(networkMode) && result.mode === networkMode && result.blob.size <= maxUpload && !inspected?.aceMarker && !result.sidecars.has('.acm') && !sending);\n  }\n  if (!embedded) uploadStatus.textContent = 'Der Drucker-Upload steht im Orca-Tab zur Verfügung.';\n  async function detectHost(force = false) {\n    if (!embedded || sending || confirmation || (manualHost && !force)) return;\n    if (force) manualHost = false;\n    if (!lookup) {\n      detectionStatus.textContent = 'Druckeradresse wird aus Orca gelesen …';\n      lookup = orcaRequest('printer', {}, 4000).then(async printer => {\n        if (manualHost) return;\n        host.value = printer?.address || savedHost;\n        await probeHost(printer ? `Orca-Profil: ${printer.preset}` : 'Manuelle Druckeradresse');\n      }).catch(() => {\n        if (manualHost) return;\n        host.value = savedHost;\n        void probeHost('Manuelle Druckeradresse');\n      }).finally(() => { lookup = null; });\n    }\n    await lookup;\n  }\n  async function probeHost(source) {\n    const current = ++probeTicket, address = host.value.trim(), previous = fixMode();\n    const updateMode = async mode => {\n      networkMode = mode;\n      if (previous !== fixMode() && inspected) await build();\n      refresh();\n    };\n    if (!embedded || !address) {\n      detectionStatus.textContent = 'Keine Druckeradresse hinterlegt. Eine Datei für USB lässt sich trotzdem speichern.';\n      await updateMode('unknown');\n      return;\n    }\n    detectionStatus.textContent = `${source} · Verbindung wird geprüft …`;\n    let mode;\n    try { mode = await orcaRequest('probe', {printer:address}, 8500); }\n    catch { mode = 'unknown'; }\n    if (current !== probeTicket || address !== host.value.trim()) return;\n    const labels = {\n      moonraker:'Rinkhals / Moonraker erkannt.',\n      stock:'Kobra 3 Max mit Original-Firmware erkannt. Anycubic-LAN-Upload verfügbar.',\n      stock_offline:'Kobra 3 Max erkannt. LAN-Modus aktivieren oder die Datei per USB übertragen.',\n      unknown:'Kein unterstützter LAN-Dienst erreichbar. Die korrigierte Datei kann für USB gespeichert werden.'\n    };\n    detectionStatus.textContent = `${source} · ${labels[mode] || labels.unknown}`;\n    await updateMode(mode);\n  }\n  firmware.onchange = () => build();\n  host.onchange = () => probeHost('Manuelle Druckeradresse');\n  detectButton.disabled = !embedded;\n  detectButton.onclick = () => detectHost(true);\n  if (embedded) {\n    window.addEventListener('focus', () => void detectHost());\n    document.addEventListener('visibilitychange', () => {\n      if (!document.hidden) void detectHost();\n    });\n    void detectHost();\n  }\n  host.oninput = () => {\n    manualHost = true;\n    ++probeTicket;\n    const previous = fixMode();\n    networkMode = 'unknown';\n    if (previous !== fixMode() && inspected) void build();\n    refresh();\n    savedHost = host.value.trim();\n    confirmation = null;\n    uploadConfirm.hidden = true;\n    detectionStatus.textContent = savedHost ? 'Adresse manuell eingegeben.' : '';\n    try { localStorage.setItem('kobra-fixer-printer', savedHost); } catch {}\n  };\n\n  function download(blob, name) {\n    const url = URL.createObjectURL(blob), a = document.createElement('a');\n    a.href = url; a.download = name; document.body.append(a); a.click(); a.remove();\n    setTimeout(() => URL.revokeObjectURL(url), 30000);\n  }\n  function row(text, list = changes) {\n    const item = document.createElement('li');\n    item.textContent = text;\n    list.append(item);\n    return item;\n  }\n\n  async function build() {\n    const current = ++revision, data = inspected;\n    result = null; plan = null; confirmation = null; uploadConfirm.hidden = true; report.hidden = true; changes.replaceChildren(); rinkhalsChanges.replaceChildren(); refresh();\n    if (!data) return;\n    status.textContent = 'Mögliche Reparaturen werden ermittelt …';\n    try {\n      const requestedMapping = mappingText.value.trim();\n      const mode = fixMode();\n      const stockOnly = mode === 'stock';\n      const mapping = !stockOnly && requestedMapping ? aceMapping(data, requestedMapping) : undefined;\n      const plateIndex = plate.valueAsNumber;\n      if (!Number.isSafeInteger(plateIndex) || plateIndex < 1) throw Error('Eine gültige Plattennummer eingeben.');\n      let archive, archiveMessage = '';\n      if (!stockOnly && archiveFile.files[0]) {\n        archiveStatus.textContent = 'Orca-Paket wird gelesen …';\n        try {\n          archive = await orcaTopFromArchive(archiveFile.files[0], plateIndex);\n          archiveMessage = `Original-Draufsicht für Platte ${plateIndex} wird verwendet.`;\n        } catch (error) {\n          archiveMessage = error.message + ' Die übrigen Fixes bleiben verfügbar.';\n        }\n      }\n      const images = await imageOptions(data, preview.files[0], top.files[0] || capturedTop, archive, stockOnly);\n      if (current !== revision) return;\n      archiveStatus.textContent = archiveMessage;\n      const embedded = data.thumbnails.some(image => !image.top);\n      showFilePreview(images.preview?.blob, embedded ? 'Vorschaubild aus der G-Code-Datei' : 'Ausgewählte Druckvorschau');\n      const options = {...images, mapping, plate:plateIndex, archive:!!archive, stockOnly, mode};\n      const checked = assemble(data, {...options, previewOnly:true});\n      plan = {checked, data, options};\n      renderReport(plan, false);\n      const modelNamed = data.fields.has('printer_model=');\n      status.textContent = modelNamed ? 'Kobra 3 Max erkannt. „Datei fixen“ wählen.'\n        : 'Die Datei enthält kein Druckermodell. „Datei fixen“ wendet die Regeln für den Kobra 3 Max an.';\n      refresh();\n    } catch (error) {\n      if (current === revision) status.textContent = error.message;\n    }\n  }\n\n  function renderReport({checked, data, options}, applied) {\n    reportTitle.textContent = applied ? 'Angewendete Fixes' : 'Prüfergebnis';\n    changes.replaceChildren();\n    rinkhalsChanges.replaceChildren();\n    for (const [key, {count,examples}] of data.removed) {\n      const item = row(`${key} · ${count} ${applied ? 'entfernt' : 'inkompatible Zeile(n) gefunden'}`);\n      const details = document.createElement('details');\n      const summary = document.createElement('summary');\n      summary.textContent = examples.length === 1 ? 'Betroffene Zeile anzeigen' : 'Betroffene Zeilen anzeigen';\n      const lines = document.createElement('ul');\n      for (const {line,text} of examples) {\n        const example = document.createElement('li'), code = document.createElement('code');\n        code.textContent = text;\n        example.append(`Zeile ${line} · `,code);\n        lines.append(example);\n      }\n      details.append(summary, lines);\n      item.append(details);\n    }\n    if (!data.removed.size) row('Keine inkompatiblen Metadaten erkannt.');\n    for (const change of checked.fixes) row(change, rinkhalsChanges);\n    if (!checked.fixes.length) row(options.stockOnly ? 'Original-Firmware: nur inkompatible Kommentare werden entfernt.' : 'Keine Änderungen an den Rinkhals-Metadaten erforderlich.', rinkhalsChanges);\n    report.hidden = false;\n  }\n\n  fix.onclick = () => {\n      if (fix.disabled) return;\n    const {data, options} = plan;\n    try {\n      const checked = assemble(data, options);\n      renderReport({checked, data, options}, true);\n      const name = checked.changed && !/\\.kobra-fixed\\.gcode$/i.test(data.file.name)\n        ? data.file.name.replace(/\\.gcode$/i,'.kobra-fixed.gcode') : data.file.name;\n      result = {...checked, name, mode:options.mode};\n      const notes = [checked.changed ? 'Korrigierte Kopie bereit.' : 'G-Code geprüft. Keine Änderungen nötig.'];\n      if (result.sidecars.size) notes.push(`${result.sidecars.size} Begleitdatei(en) im ZIP verfügbar.`);\n      if (options.archive) notes.push(`Orca-Original für Platte ${options.plate} verwendet.`);\n      if (options.schematic) notes.push('Draufsicht aus den Objektumrissen erzeugt.');\n      if (!options.stockOnly && data.objects.size > 1 && !options.top) notes.push('Für die Objektvorschau am Display wird eine Draufsicht benötigt.');\n      if (data.tools.length) notes.push(`Werkzeuge: ${data.tools.map(t=>'T'+t).join(', ')}.`);\n      if (embedded && checked.blob.size > maxUpload) notes.push('Die korrigierte Datei ist für den Upload zu groß.');\n      if (options.mapping) notes.push('ACE-Dateien gemeinsam als ZIP exportieren.');\n      else if (data.aceMarker) notes.push('Für diese ACE-Datei die vorhandene ACM-Zuordnung laden.');\n      status.textContent = notes.join(' ');\n      refresh();\n    } catch (error) { status.textContent = error.message; }\n  };\n\n  async function selectFile(selected, captured = null) {\n    const current = ++ticket;\n    ++revision; inspected = null; result = null; plan = null; report.hidden = true; changes.replaceChildren();\n    showFilePreview();\n    get('scanProgress').hidden = true;\n    accessories.disabled = true; preview.value = ''; top.value = '';\n    mappingFile.value = ''; mappingText.value = ''; plate.value = '1';\n    archiveFile.value = ''; archiveStatus.textContent = '';\n    capturedTop = captured?.top || null;\n    if (captured?.plate) plate.value = String(captured.plate);\n    refresh();\n    if (!selected) { status.textContent = 'Wähle die geslicte Platte oder eine Datei.'; return; }\n    status.textContent = 'Datei wird geprüft …';\n    const scan = get('scanProgress');\n    updateProgress(scan, 0);\n    try {\n      const data = await inspect(selected, () => current === ticket, percent => {\n        if (current === ticket) updateProgress(scan, percent);\n      });\n      if (current !== ticket) return;\n      inspected = data; accessories.disabled = false; draft.disabled = !data.tools.length;\n      try {\n        const currentPlate = JSON.parse(data.fields.get('source_info:')?.[0]?.value || '{}').plate_index;\n        if (Number.isSafeInteger(currentPlate) && currentPlate > 0) plate.value = currentPlate;\n      } catch { /* Invalid metadata can be rebuilt with the selected plate number. */ }\n      await build();\n    } catch (error) { if (current === ticket) status.textContent = error.message; }\n    finally { if (current === ticket) scan.hidden = true; }\n  }\n  file.onchange = () => {\n    get('recentState').textContent = '';\n    return selectFile(file.files[0]);\n  };\n  const recent = get('recentExport'), recentState = get('recentState');\n  recent.disabled = !embedded;\n  recent.onclick = async () => {\n    if (!embedded || sending) return;\n    const previous = ticket, progress = get('recentProgress');\n    updateProgress(progress, null);\n    recent.disabled = true;\n    try {\n      recentState.textContent = 'Geslicte Platte wird übernommen …';\n      const current = await orcaRequest('current', {}, 240000);\n      const info = current || await orcaRequest('recent');\n      if (!info) throw Error('Noch kein Kobra-Export erfasst. Nach dem Slicen „G-Code exportieren“ wählen.');\n      const parts = [];\n      for (let offset = 0; offset < info.size; offset += 512 * 1024) {\n        if (ticket !== previous) return;\n        const percent = Math.floor(offset / info.size * 100);\n        updateProgress(progress, percent);\n        recentState.textContent = `Lade ${info.name} · ${percent} %`;\n        const encoded = await orcaRequest('read', {revision:info.revision, offset});\n        const bytes = Uint8Array.from(atob(encoded), char => char.charCodeAt(0));\n        if (bytes.length !== Math.min(512 * 1024, info.size - offset)) throw Error('Der Orca-Export wurde unvollständig gelesen.');\n        parts.push(new Blob([bytes]));\n      }\n      if (ticket !== previous) return;\n      let topImage;\n      if (info.top) {\n        const image = await orcaRequest('top', {revision:info.revision});\n        topImage = new File([Uint8Array.from(atob(image), char => char.charCodeAt(0))], 'orca-top.png', {type:'image/png'});\n      }\n      if (ticket !== previous) return;\n      file.value = '';\n      recentState.textContent = `Orca-Export · ${info.name}`;\n      await selectFile(new File(parts, info.name), {...info, top:topImage});\n    } catch (error) {\n      if (ticket === previous) recentState.textContent = error.message;\n    } finally { recent.disabled = false; progress.hidden = true; }\n  };\n\n  preview.onchange = top.onchange = archiveFile.onchange = plate.onchange = mappingText.onchange = build;\n  mappingFile.onchange = async () => {\n    const current = ticket, selected = mappingFile.files[0];\n    if (!selected) return;\n    try {\n      if (selected.size > 1024 * 1024) throw Error('Die ACE-Zuordnungsdatei ist zu groß.');\n      const text = await selected.text();\n      if (current !== ticket || selected !== mappingFile.files[0]) return;\n      mappingText.value = text;\n      await build();\n    } catch (error) { if (current === ticket) status.textContent = error.message; }\n  };\n  draft.onclick = () => {\n    if (!inspected) return;\n    mappingText.value = JSON.stringify(suggestedMapping(inspected), null, 2);\n    mappingText.focus();\n  };\n  save.onclick = () => {\n    if (result) download(result.blob,result.name);\n  };\n  saveZip.onclick = async () => {\n    if (!result || packing) return;\n    const job = result, stem = job.name.replace(/\\.gcode$/i,'');\n    const entries = [[job.name,job.blob], ...[...job.sidecars].map(([key,blob]) =>\n      [key === '.acm' ? stem + key : `.thumbs/${stem}-${key}.png`,blob])];\n    packing = true; refresh(); get('zipStatus').textContent = 'ZIP wird erstellt …';\n    try {\n      const progress = get('zipProgress');\n      updateProgress(progress, 0);\n      const blob = await zipFiles(entries, percent => updateProgress(progress, percent));\n      download(blob,stem + '.zip');\n      get('zipStatus').textContent = 'ZIP erstellt. G-Code, ACM und .thumbs gemeinsam entpacken.';\n    } catch (error) { get('zipStatus').textContent = error.message; }\n    finally { packing = false; get('zipProgress').hidden = true; refresh(); }\n  };\n  upload.onclick = async () => {\n    if (upload.disabled || confirmation) return;\n    await detectHost();\n    if (upload.disabled || confirmation) return;\n    const printer = host.value.trim();\n    if (!printer) { uploadStatus.textContent = 'Gib die Druckeradresse ein.'; return; }\n    confirmation = {job:result, printer, mode:networkMode};\n    get('uploadPrompt').textContent = `${result.name} an ${printer} senden?`;\n    uploadConfirm.hidden = false;\n    get('uploadNo').focus();\n  };\n  get('uploadNo').onclick = () => {\n    confirmation = null;\n    uploadConfirm.hidden = true;\n    upload.focus();\n  };\n  get('uploadYes').onclick = async () => {\n    if (!confirmation || upload.disabled || confirmation.job !== result) return;\n    const {job, printer, mode} = confirmation;\n    confirmation = null;\n    uploadConfirm.hidden = true;\n    sending = true;\n    file.disabled = true;\n    host.disabled = true;\n    firmware.disabled = true;\n    refresh();\n    progressLabel = '';\n    showUploadProgress('Upload wird vorbereitet', null);\n    try {\n      const info = await sendWithOrca(job, printer, mode);\n      updateProgress(uploadProgress, 100);\n      uploadStatus.textContent = info.mode === 'stock'\n        ? `Anycubic LAN meldet Upload erfolgreich: ${info.name}. Datei am Drucker prüfen.`\n        : `Datei im Druckerspeicher bestätigt: ${info.name}. Kein Druck gestartet oder eingeplant.`;\n    } catch (error) {\n      uploadProgress.hidden = true;\n      uploadStatus.textContent = `${error.message} Prüfe vor einem erneuten Versuch die Dateiliste am Drucker.`;\n    } finally {\n      sending = false;\n      file.disabled = false;\n      host.disabled = false;\n      firmware.disabled = false;\n      refresh();\n    }\n  };\n})();\n</script>\n</body>\n</html>\n"


def storage():
    return Path(orca.host.plugin.storage())


def checked_name(name):
    if not isinstance(name, str) or not name.lower().endswith(".gcode"):
        raise ValueError("Eine .gcode-Datei wird benötigt.")
    return name.replace("\\", "/").rsplit("/", 1)[-1]


def printer_address(value):
    if not isinstance(value, str):
        raise ValueError("Gib die lokale IPv4-Adresse des Druckers ein.")
    try:
        address = ipaddress.IPv4Address(value)
    except ipaddress.AddressValueError as exc:
        raise ValueError("Gib die IPv4-Adresse ohne URL oder Port ein.") from exc
    private = address.packed[0] == 10 or address.packed[:2] == bytes((192, 168)) or (
        address.packed[0] == 172 and 16 <= address.packed[1] <= 31
    )
    if not private:
        raise ValueError("Für den Upload ist eine private LAN-Adresse erforderlich.")
    return str(address)


def detected_printer():
    try:
        bundle = orca.host.preset_bundle()
        preset = bundle.current_printer_preset()
        if preset.config_value("printer_model") != "Anycubic Kobra 3 Max":
            return None
        value = (preset.config_value("print_host") or "").strip()
        address = urlsplit(value if "://" in value else "http://" + value)
        if (
            address.scheme != "http" or address.port not in (None, 80, 18910)
            or address.username is not None or address.password is not None
            or address.path not in ("", "/") or address.query or address.fragment
        ):
            return None
        return {"address": printer_address(address.hostname), "preset": preset.name}
    except (AttributeError, RuntimeError, ValueError):
        return None


def read_printer_json(host, port, path):
    connection = http.client.HTTPConnection(host, port, timeout=2.5)
    try:
        connection.request("GET", path)
        response = connection.getresponse()
        if response.status != 200:
            return {}
        value = json.loads(response.read(256 * 1024))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError, http.client.HTTPException):
        return {}
    finally:
        connection.close()


def printer_transport(host):
    moonraker = read_printer_json(host, 80, "/server/info").get("result")
    if isinstance(moonraker, dict) and isinstance(moonraker.get("moonraker_version"), str):
        return "moonraker", None

    info = read_printer_json(host, 18910, "/info")
    if str(info.get("modelId")) != "20026":
        return "unknown", None
    if str(info.get("ctrlType", "")).lower() == "cloud":
        return "stock_offline", None
    # Use the printer-issued upload URL, only on the already selected host. The signed
    # query is never returned to the WebView, logged, saved, or sent to another host.
    advertised = info.get("fileUploadurl")
    if isinstance(advertised, str):
        url = urlsplit(advertised)
        if (url.scheme, url.hostname, url.port, url.path) == ("http", host, 18910, "/gcode_upload") and (
            url.username is None and url.password is None and not url.fragment
            and re.fullmatch(r"s=[a-zA-Z0-9._~+%=-]+", url.query)
        ):
            return "stock", url.path + "?" + url.query
    return "stock_offline", None


def printer_upload(path, filename, host, expected, progress):
    progress("detect", None)
    mode, endpoint = printer_transport(host)
    if mode != expected:
        raise OSError("Der erkannte Drucker oder Übertragungsweg hat sich geändert. Bitte Verbindung erneut prüfen.")
    stem = re.sub(r"[^a-zA-Z0-9_.-]", "_", filename[:-6]).lstrip(".")[:90] or "kobra"
    remote = f"{stem}-{uuid.uuid4().hex[:8]}.gcode"
    boundary = uuid.uuid4().hex
    size = path.stat().st_size
    if mode == "moonraker":
        port, endpoint, field = 80, "/server/files/upload", "file"
        fields = {"root": "gcodes", "print": "false"}
    else:
        port, field = 18910, "gcode"
        fields = {"filename": remote}
    start = "".join(
        f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'
        for key, value in fields.items()
    ) + (
        f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; filename="{remote}"\r\n'
        'Content-Type: application/octet-stream\r\n\r\n'
    )
    start = start.encode("ascii")
    end = f"\r\n--{boundary}--\r\n".encode("ascii")
    connection = http.client.HTTPConnection(host, port, timeout=180)
    try:
        connection.putrequest("POST", endpoint)
        connection.putheader("Content-Type", f"multipart/form-data; boundary={boundary}")
        connection.putheader("Content-Length", str(len(start) + size + len(end)))
        if mode == "stock":
            connection.putheader("X-File-Length", str(size))
        connection.endheaders()
        connection.send(start)
        sent, last_percent = 0, -1
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(CHUNK), b""):
                connection.send(chunk)
                sent += len(chunk)
                percent = sent * 100 // size
                if percent != last_percent:
                    progress("transfer", percent)
                    last_percent = percent
        connection.send(end)
        progress("response", None)
        response = connection.getresponse()
        payload = response.read(1024 * 1024)
        if mode == "stock":
            if response.status != 200:
                raise OSError(f"Anycubic LAN: HTTP {response.status}. Prüfe LAN-Modus und Dateiliste.")
            try:
                reply = json.loads(payload)
            except ValueError:
                reply = None
                if payload.strip().lower() not in (b"", b"ok", b"success"):
                    raise OSError("Der Drucker hat keine eindeutige Upload-Antwort geliefert.") from None
            if reply is not None and not (
                isinstance(reply, dict) and (str(reply.get("code")) == "200" or reply.get("success") is True)
            ):
                raise OSError("Anycubic LAN hat den Upload nicht bestätigt. Prüfe die Dateiliste.")
            return {"name": remote, "mode": mode}

        if response.status != 201:
            raise OSError(f"Moonraker meldet HTTP {response.status}.")
        data = json.loads(payload)
        data = data.get("result", data)
        if (
            data.get("item", {}).get("root") != "gcodes"
            or data["item"].get("path") != remote
            or data["item"].get("size") != size
            or data.get("print_started") is not False
            or data.get("print_queued") is not False
        ):
            raise OSError("Upload nicht eindeutig bestätigt. Bitte Dateiliste und Druckstatus prüfen.")
        progress("verify", None)
        connection.request("GET", f"/server/files/metadata?filename={quote(remote)}")
        response = connection.getresponse()
        metadata = json.loads(response.read(1024 * 1024)).get("result", {})
        if response.status != 200 or metadata.get("filename") != remote or metadata.get("size") != size:
            raise OSError("Die Datei konnte am Drucker nicht eindeutig bestätigt werden.")
        return {"name": remote, "mode": mode}
    except http.client.HTTPException:
        raise OSError("Die Druckerverbindung endete vor der Upload-Bestätigung.") from None
    finally:
        connection.close()


def current_mcp():
    for port in range(13618, 13628):
        connection = http.client.HTTPConnection("127.0.0.1", port, timeout=0.35)
        try:
            connection.request("GET", "/mcp")
            response = connection.getresponse()
            if response.status != 200:
                continue
            identity = json.loads(response.read(256 * 1024)).get("instance")
            if (
                isinstance(identity, dict)
                and identity.get("pid") == os.getpid()
                and identity.get("port") == port
                and isinstance(identity.get("instance_id"), str)
                and identity["instance_id"]
            ):
                return identity
        except (OSError, ValueError, AttributeError, http.client.HTTPException):
            continue
        finally:
            connection.close()
    return None


def export_current_plate(folder, instance):
    revision = uuid.uuid4().hex
    archive = folder / f"{revision}.gcode.3mf"
    gcode = folder / f"{revision}.gcode"
    top = folder / f"{revision}.png"
    request = {
        "jsonrpc": "2.0", "id": 1, "method": "tools/call",
        "params": {"name": "export_gcode", "arguments": {"output_path": str(archive)},
                   "_meta": {"orcamcp/instance": instance["instance_id"]}}
    }
    connection = http.client.HTTPConnection("127.0.0.1", int(instance["port"]), timeout=180)
    complete = False
    try:
        connection.request("POST", "/mcp", json.dumps(request), {"Content-Type": "application/json"})
        response = connection.getresponse()
        payload = json.loads(response.read(2 * 1024 * 1024))
        result = payload.get("result", {})
        answer = result.get("structuredContent") or json.loads(result.get("content", [{}])[0].get("text", "{}"))
        if response.status != 200 or answer.get("status") != "success":
            raise ValueError(answer.get("message") or payload.get("error", {}).get("message") or "Aktuelle Platte konnte nicht exportiert werden.")
        with zipfile.ZipFile(archive) as sliced:
            entries = [entry for entry in sliced.infolist() if re.fullmatch(r"Metadata/plate_\d+\.gcode", entry.filename)]
            if len(entries) != 1 or not 0 < entries[0].file_size <= MAX_UPLOAD:
                raise ValueError("Das Orca-Paket enthält keine eindeutig ausgewählte G-Code-Platte.")
            plate = int(re.search(r"plate_(\d+)", entries[0].filename)[1])
            with sliced.open(entries[0]) as source, gcode.open("xb") as target:
                shutil.copyfileobj(source, target, CHUNK)
            picture = f"Metadata/top_{plate}.png"
            if picture in sliced.namelist() and 0 < sliced.getinfo(picture).file_size <= CHUNK:
                top.write_bytes(sliced.read(picture))
        project = (instance.get("project") or {}).get("name") or f"Platte-{plate}"
        name = checked_name(f"{project}-Platte-{plate}.gcode")
        info = {"name": name, "size": gcode.stat().st_size, "revision": revision, "plate": plate, "top": top.exists()}
        with export_lock:
            manifest = folder / "recent.json"
            previous = json.loads(manifest.read_text(encoding="utf-8")).get("revision") if manifest.exists() else None
            staging = folder / f"{revision}.json"
            staging.write_text(json.dumps(info), encoding="utf-8")
            staging.replace(manifest)
            complete = True
            if isinstance(previous, str) and re.fullmatch(r"[a-f0-9]{32}", previous):
                for suffix in (".gcode", ".png"):
                    (folder / f"{previous}{suffix}").unlink(missing_ok=True)
        return info
    finally:
        connection.close()
        archive.unlink(missing_ok=True)
        if not complete:
            gcode.unlink(missing_ok=True)
            top.unlink(missing_ok=True)
            (folder / f"{revision}.json").unlink(missing_ok=True)


class KobraExport(orca.slicing.SlicingPipelineCapabilityBase):
    def get_name(self):
        return "Kobra-Export an Fixer übergeben"

    def execute(self, ctx):
        if ctx.step != orca.slicing.Step.psGCodePostProcess:
            return orca.ExecutionResult.success()
        if ctx.config_value("printer_model") != "Anycubic Kobra 3 Max" or ctx.host != "File":
            return orca.ExecutionResult.skipped()
        if not ctx.gcode_path:
            return orca.ExecutionResult.skipped()
        stage = None
        try:
            source = Path(ctx.gcode_path)
            output = ctx.output_name or source.name
            if output.lower().endswith(".gcode.3mf"):
                output = output[:-4]
            name = checked_name(output)
            folder = storage()
            revision = uuid.uuid4().hex
            stage = folder / f"{revision}.part"
            with source.open("rb") as original, stage.open("xb") as snapshot:
                shutil.copyfileobj(original, snapshot, CHUNK)
            if ctx.cancelled():
                return orca.ExecutionResult.skipped()
            info_stage = stage.with_suffix(".json")
            with export_lock:
                info = folder / "recent.json"
                previous = None
                if info.exists():
                    previous = json.loads(info.read_text(encoding="utf-8")).get("revision")
                recent = folder / f"{revision}.gcode"
                info_stage.write_text(json.dumps({
                    "name": name, "size": stage.stat().st_size, "revision": revision
                }), encoding="utf-8")
                stage.replace(recent)
                info_stage.replace(info)
                if isinstance(previous, str) and re.fullmatch(r"[a-f0-9]{32}", previous):
                    for suffix in (".gcode", ".png"):
                        (folder / f"{previous}{suffix}").unlink(missing_ok=True)
            return orca.ExecutionResult.success("Export im Kobra-Fixer verfügbar.")
        except (OSError, ValueError, RuntimeError) as error:
            return orca.ExecutionResult.failure(orca.PluginResult.RecoverableError, str(error))
        finally:
            if stage is not None:
                stage.unlink(missing_ok=True)
                stage.with_suffix(".json").unlink(missing_ok=True)


class KobraPage(orca.pages.PagesPluginCapabilityBase):
    def __init__(self):
        super().__init__()
        self.pending = None
        self.sending = False
        self.exporting = False

    def get_name(self):
        return "Kobra-Fixer"

    def get_ui(self):
        return HTML

    def _recent(self, data):
        folder = storage()
        with export_lock:
            info_path = folder / "recent.json"
            if not info_path.is_file():
                return None
            info = json.loads(info_path.read_text(encoding="utf-8"))
            if data["type"] == "recent":
                return info
            if data["type"] == "top":
                revision = info["revision"]
                if revision != data.get("revision") or not re.fullmatch(r"[a-f0-9]{32}", revision) or not info.get("top"):
                    raise ValueError("Draufsicht nicht mehr verfügbar.")
                return base64.b64encode((folder / f"{revision}.png").read_bytes()).decode("ascii")
            offset = data.get("offset")
            if info["revision"] != data.get("revision") or type(offset) is not int or not 0 <= offset < info["size"]:
                raise ValueError("Der letzte Export hat sich geändert. Bitte erneut laden.")
            revision = info["revision"]
            if not isinstance(revision, str) or not re.fullmatch(r"[a-f0-9]{32}", revision):
                raise ValueError("Der gespeicherte Export ist ungültig.")
            with (folder / f"{revision}.gcode").open("rb") as stream:
                stream.seek(offset)
                return base64.b64encode(stream.read(CHUNK)).decode("ascii")

    def _upload(self, data):
        action = data["type"]
        if action == "begin":
            if self.sending:
                raise ValueError("Ein Upload läuft bereits.")
            if self.pending is not None:
                self.pending["path"].unlink(missing_ok=True)
                self.pending = None
            size = data.get("size")
            if type(size) is not int or not 0 < size <= MAX_UPLOAD:
                raise ValueError("Ungültige Upload-Größe.")
            name = checked_name(data.get("name"))
            printer = printer_address(data.get("printer"))
            mode = data.get("mode")
            if mode not in ("moonraker", "stock"):
                raise ValueError("Der Übertragungsweg muss zuerst automatisch geprüft werden.")
            token = uuid.uuid4().hex
            path = storage() / f"send-{token}.part"
            path.touch(exist_ok=False)
            self.pending = {"name": name, "size": size, "path": path, "token": token, "written": 0, "printer": printer, "mode": mode}
            return token
        job = self.pending
        if not job or data.get("token") != job["token"]:
            raise ValueError("Upload-Sitzung abgelaufen.")
        if action == "cancel":
            self.pending = None
            job["path"].unlink(missing_ok=True)
            return None
        encoded = data.get("bytes")
        if not isinstance(encoded, str) or len(encoded) > ((CHUNK + 2) // 3) * 4:
            raise ValueError("Ungültiger Dateiabschnitt.")
        chunk = base64.b64decode(encoded, validate=True)
        if not chunk or len(chunk) > CHUNK or job["written"] + len(chunk) > job["size"]:
            raise ValueError("Dateiabschnitt ist größer als erwartet.")
        with job["path"].open("ab") as stream:
            stream.write(chunk)
        job["written"] += len(chunk)
        return job["written"]

    def on_message(self, data):
        if not isinstance(data, dict) or type(data.get("id")) is not int:
            return
        identifier = data["id"]
        try:
            action = data["type"]
            if action == "printer":
                result = detected_printer()
            elif action == "probe":
                host = printer_address(data.get("printer"))
                threading.Thread(target=self._probe, args=(identifier, host), daemon=True).start()
                return
            elif action in ("recent", "read", "top"):
                result = self._recent(data)
            elif action == "current":
                if self.exporting:
                    raise ValueError("Orca exportiert die Platte bereits.")
                folder = storage()
                self.exporting = True
                try:
                    threading.Thread(target=self._export, args=(identifier, folder), daemon=True).start()
                except Exception:
                    self.exporting = False
                    raise
                return
            elif action in ("begin", "chunk", "cancel"):
                result = self._upload(data)
            elif action == "finish":
                job = self.pending
                if not job or data.get("token") != job["token"] or job["written"] != job["size"]:
                    raise ValueError("Die Datei wurde unvollständig an Orca übergeben.")
                self.sending = True
                try:
                    threading.Thread(target=self._send, args=(identifier, job), daemon=True).start()
                except Exception:
                    self.sending = False
                    raise
                self.pending = None
                return
            else:
                raise ValueError("Unbekannte Aktion.")
            self.post_message({"id": identifier, "result": result})
        except (OSError, ValueError, RuntimeError, KeyError) as error:
            self.post_message({"id": identifier, "error": str(error)})

    def _export(self, identifier, folder):
        try:
            instance = current_mcp()
            reply = {"result": export_current_plate(folder, instance) if instance else None}
        except (OSError, ValueError, KeyError, http.client.HTTPException, zipfile.BadZipFile) as error:
            reply = {"error": str(error)}
        finally:
            self.exporting = False
        self.post_message({"id": identifier, **reply})

    def _probe(self, identifier, host):
        try:
            mode, _ = printer_transport(host)
            self.post_message({"id": identifier, "result": mode})
        except (OSError, ValueError):
            self.post_message({"id": identifier, "error": "Druckerantwort konnte nicht geprüft werden."})

    def _send(self, identifier, job):
        try:
            def report(stage, percent):
                self.post_message({"id": identifier, "progress": {"stage": stage, "percent": percent}})

            reply = {"result": printer_upload(job["path"], job["name"], job["printer"], job["mode"], report)}
        except (OSError, ValueError, http.client.HTTPException) as error:
            reply = {"error": str(error)}
        finally:
            self.sending = False
            try:
                job["path"].unlink(missing_ok=True)
            except OSError:
                pass
        self.post_message({"id": identifier, **reply})


@orca.plugin
class KobraFixer(orca.base):
    def register_capabilities(self):
        orca.register_capability(KobraPage)
        orca.register_capability(KobraExport)
        orca.request_permissions(threading=True)
