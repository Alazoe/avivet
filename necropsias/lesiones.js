// ══ Diferenciales por lesión y cómo confirmarlos ════════════════════
// Transcrito de la wiki AviVet, página «lesiones-macroscopicas-por-organo»
// (v1, 2026-11-30), que resume el cap. 2 y la tabla de confirmación del cap. 3
// del Atlas de Majó y Dolz 2019. La wiki es la fuente de verdad: si cambia la
// página, cambiar aquí, sin agregar lesiones ni causas que no estén allá.
// Cada fila: [lesión, aspecto, causas sugeridas]. Texto con <b>/<i> (estático).

var FUENTE_ATLAS = 'Majó N, Dolz R. 2019. Atlas of Avian Necropsy.';
var ATLAS_INTRO = 'Sugerencias para el diferencial, no diagnósticos: casi ninguna lesión macroscópica es patognomónica. El tipo de exudado (mucoso, fibrinoso, hemorrágico, fibrinonecrótico) es lo que más orienta en el respiratorio y el digestivo. Cruzar con la edad, la historia y los demás órganos.';

var LESIONES_ATLAS = {
  externo: [{ t:'Piel y subcutáneo', nota:'Qué evaluar: color, nódulos, costras, úlceras y su distribución. Muchas lesiones de piel se ven mejor en el matadero.', filas:[
    ['Hemorragias cutáneas', 'Localizadas o generalizadas; luego azuladas o verdosas, con costra', 'Influenza aviar (patas, cresta cianótica y necrótica), anemia infecciosa (alas), trauma'],
    ['Palidez', 'Cresta y patas', 'Malabsorción (coccidiosis), anemia'],
    ['Melanosis', 'Negro en subcutáneo; patas verdosas', 'Genética, sin significado patológico'],
    ['Dermatitis', 'Roja, edematosa y congestiva; o con costras', 'Trauma, <i>Clostridium</i> (gangrenosa), viruela (costras), deficiencia de ácido pantoténico (patas)'],
    ['Onfalitis', 'Ombligo inflamado en pollito', 'Infección bacteriana local'],
    ['Pododermatitis', 'Úlcera focal en la almohadilla, luego costra y granuloma', 'Cama de mala calidad, más contaminación bacteriana'],
    ['Foliculitis', 'Folículos engrosados', '<b>Marek</b> (linfoma cutáneo); bacterias; carcinoma escamoso → histología'],
    ['Celulitis', 'Engrosamiento con exudado amarillo gelatinoso o fibrinocaseoso; cloaca, ingle, patas', '<i>E. coli</i> secundario a herida o septicemia; <b>barbillas hinchadas con caseoso: cólera aviar</b> (<i>P. multocida</i>)'],
    ['Quiste esternal', 'Bursa de la quilla con exudado seroso', 'Ave echada sobre la quilla de forma continua']
  ]}],
  respiratorio: [{ t:'Aparato respiratorio', nota:'Los cuadros respiratorios son multifactoriales, con un agente primario y otros secundarios, y suelen tener más de un patógeno. Las lesiones rara vez son específicas.', filas:[
    ['Conjuntivitis', 'Congestión, exudado de seroso a supurativo; a veces queratitis', 'LTI, metapneumovirus, coriza, Mycoplasma, deficiencias vitamínicas, <b>amoníaco</b>'],
    ['Rinitis catarral', 'Mucosa congestiva con moco; moco en las nares', 'Polvo y amoníaco del galpón, metapneumovirus, BI'],
    ['Rinitis fibrinosa', 'Fibrina en las fosas', 'Igual que la rinitis catarral, más grave'],
    ['Sinusitis infraorbital', 'Hinchazón periorbital; moco o fibrina al abrir el seno', '<b>Mycoplasma, <i>Avibacterium paragallinarum</i> (coriza), metapneumovirus</b>, en general con contaminantes'],
    ['Petequias laríngeas', 'Entrada de la laringe', 'Irritación ambiental; BI'],
    ['Traqueítis catarral', 'Moco en la luz', '<b>BI, metapneumovirus, Mycoplasma, <i>Bordetella avium</i></b> (la más común)'],
    ['Traqueítis hemorrágica', 'Exudado con sangre', '<b>LTI o Newcastle</b>; casos graves de BI'],
    ['Traqueítis fibrinonecrótica', 'Fibrina o caseoso, a veces un molde tubular o un tapón laríngeo', '<b>LTI o viruela</b>. Se separan por histología: inclusiones intranucleares con sincitios (LTI) frente a intracitoplasmáticas con hiperplasia (viruela)'],
    ['Congestión pulmonar', 'Pulmón rojo', 'Común e inespecífica'],
    ['Neumonía fibrinopurulenta', 'Fibrina y pus en superficie y parabronquios; pulmón firme', '<i>E. coli</i>, <i>O. rhinotracheale</i>, <i>P. multocida</i>; septicemia por <i>Salmonella</i> Typhimurium; rara vez <i>Chlamydia</i>'],
    ['Neumonía granulomatosa', 'Nódulos de 1–2 mm a grandes', '<b>Aspergillus</b> (lo más común), <i>Ochroconis</i>, cigomicetos; tuberculosis. Se confunde con tumor → histología'],
    ['Tumores pulmonares', 'Nódulos', 'Poco frecuentes; el más común es el linfoma de <b>Marek</b>'],
    ['Aerosaculitis fibrinosa', 'Primero opacidad; luego espuma y fibrina', 'Siempre bacterias: <b>Mycoplasma, <i>E. coli</i>, <i>P. multocida</i></b>'],
    ['Aerosaculitis granulomatosa', 'Nódulos o placas', 'Hongos (aspergilosis)']
  ]}],
  digestivo: [{ t:'Aparato digestivo', nota:'Los cambios del contenido intestinal no son patognomónicos ni muy indicativos del agente en la mayoría de los casos.', filas:[
    ['Estomatitis ulcerativa o fibrinonecrótica', 'Úlceras con fibrina en boca o paladar', 'Cáusticos (amonio cuaternario, sulfato de cobre), <b>tricotecenos</b>'],
    ['Estomatitis proliferativa', 'Epitelio engrosado que se ulcera', 'Viruela, tricomoniasis, candidiasis'],
    ['Buche dilatado', 'Buche grande de pared fina', 'Esporádico: exceso de agua, parálisis, impactación'],
    ['Metaplasia escamosa', 'Placas engrosadas en el esófago', '<b>Deficiencia de vitamina A</b>'],
    ['Esofagitis e ingluvitis', 'Pared gruesa con áreas blancas', '<b><i>Candida albicans</i></b>, <i>Trichomonas gallinae</i>'],
    ['Proventrículo dilatado', 'Grande, pared fina', 'Esporádico; reovirus (síndrome de malabsorción)'],
    ['Hemorragias del proventrículo', 'Difusas o alrededor de las glándulas', '<b>Gumboro, Newcastle</b>; también inespecíficas'],
    ['Proventriculitis', 'Pared engrosada, glándulas dilatadas', 'Dieta (enzimas, tipo), adenovirus, Newcastle, micotoxinas; proventriculitis viral transmisible'],
    ['Tumor del proventrículo', 'Igual que la proventriculitis', 'Linfoma (Marek o leucosis) → histología'],
    ['Ventriculitis ulcerativa', 'Úlceras bajo la coilina, focales o generalizadas', 'Ayuno, dieta, micotoxinas, hongos'],
    ['Invaginación u obstrucción', 'Segmento necrótico; impactación', 'Peristaltismo fuerte con diarrea; <b>nematodos masivos en traspatio o extensivo</b>'],
    ['Enteritis catarral', 'Contenido más líquido y de otro color; diarrea en las plumas de la cloaca', 'Toxinas bacterianas, malabsorción, nutrición; <b><i>E. acervulina</i>: puntos blancos en el duodeno</b>; nematodos'],
    ['Enteritis ulcerativa', 'Úlceras', '<i>Clostridium colinum</i> (perdices)'],
    ['Enteritis fibrinonecrótica', 'Fibrina y necrosis de la pared', '<b>Enteritis necrótica por <i>C. perfringens</i></b>'],
    ['Enteritis hemorrágica', 'Sangre en la luz', '<b><i>E. necatrix</i>, <i>E. maxima</i></b> (petequias en la serosa del yeyuno); enteritis hemorrágica del pavo'],
    ['Enteritis granulomatosa', 'Nódulos en la pared', 'Bacterias, tuberculosis'],
    ['Tiflitis fibrinonecrótica', 'Fibrina o moldes caseosos en los ciegos', '<b><i>Salmonella</i></b>; histomoniasis en pavos'],
    ['Tiflitis hemorrágica', 'Sangre en los ciegos; heces con sangre en el galpón', '<b><i>E. tenella</i></b>'],
    ['Neoplasia intestinal', '—', 'Linfoma (Marek o leucosis)'],
    ['Necrosis pancreática', 'Hemorragias en el páncreas', '<b>Influenza aviar, Newcastle</b>. Los puntos blancos difusos no tienen significado']
  ]}],
  higado: [{ t:'Hígado', nota:'Evaluar tamaño, color y consistencia. Pocas lesiones hepáticas son específicas a simple vista: lo habitual es necesitar histología.', filas:[
    ['Lipidosis o esteatosis', 'Amarillo difuso, grande, <b>blando</b>', 'Hígado y riñón graso (pollos), <b>hígado graso hemorrágico (ponedoras)</b>, micotoxinas, alta demanda metabólica, ayuno'],
    ['Amiloidosis', 'Grande y amarillo, pero de <b>consistencia normal</b>', 'Infección crónica (colibacilosis, tuberculosis)'],
    ['Fibrosis', 'Pequeño, firme, cápsula gruesa, pálido', 'Inespecífica: ascitis, intoxicación crónica'],
    ['Hemorragias', 'Petequias o equimosis en superficie y parénquima', 'Hepatitis por cuerpos de inclusión, micotoxinas'],
    ['Hematoma subcapsular', 'Más o menos extenso', 'Trauma; <b>favorecido por la lipidosis</b>'],
    ['Perihepatitis', 'Fibrina sobre la cápsula', 'Poliserositis por septicemia bacteriana'],
    ['Hepatitis', 'Pálido con petequias (cuerpos de inclusión); <b>focos blancos múltiples (septicemia bacteriana)</b>; focos amarillos con centro oscuro (histomoniasis en pavos); vesícula engrosada (colangiohepatitis por <i>C. perfringens</i>)', 'Según el patrón'],
    ['Linfoma', 'Focos blancos múltiples o hígado muy agrandado', 'Marek, leucosis, enfermedad linfoproliferativa del pavo']
  ]}],
  linfoide: [
    { t:'Aparato cardiovascular', nota:'El corazón del ave es cónico. La pared del ventrículo derecho y la del izquierdo guardan una proporción de grosor de 1:4.', filas:[
      ['Síndrome de hipertensión pulmonar', 'Ascitis más dilatación e hipertrofia del ventrículo derecho; a veces hidropericardio', 'Crecimiento rápido, altura, <b>intoxicación por sodio</b>'],
      ['Hidropericardio', 'Líquido seroso en el pericardio', 'Ascitis e insuficiencia cardíaca; hepatitis por cuerpos de inclusión (adenovirus)'],
      ['Gota visceral', 'Depósitos blancos de uratos en el pericardio y las serosas', '<b>Falla renal</b>'],
      ['Pericarditis fibrinosa', 'Fibrina en el pericardio; suele venir con perihepatitis y aerosaculitis (<b>poliserositis</b>)', 'Septicemia, casi siempre <b><i>E. coli</i></b>'],
      ['Linfoma miocárdico', 'Nódulos blancos', 'Marek'],
      ['Rotura aórtica', 'Hemorragia masiva en la cavidad', 'Pavos machos']
    ]},
    { t:'Sistema linfohematopoyético', nota:'Evaluar tamaño y color. El timo y la bolsa involucionan con la edad: el tamaño se juzga según la edad.', filas:[
      ['Atrofia del timo', 'Timo muy pequeño; a veces médula ósea pálida', '<b>Anemia infecciosa</b> (la más común en broilers); petequias inespecíficas'],
      ['Esplenomegalia', 'Bazo grande con puntos blancos miliares', 'Respuesta a antígeno circulante; <b>colisepticemia</b>'],
      ['Esplenitis granulomatosa', 'Nódulos blancos', 'Tuberculosis'],
      ['Bazo con linfoma', 'Agrandado, nódulos', 'Marek, leucosis'],
      ['Atrofia de la bursa', 'Bursa pequeña', 'Inespecífica: nutrición, micotoxinas, Marek, reovirus; Gumboro en fase tardía'],
      ['Bursitis', 'Bursa grande con edema peribursal y hemorragias', '<b>Gumboro agudo</b>; a veces bacterias (no confundir)'],
      ['Linfoma de la bursa', 'Agrandamiento mayor que en la bursitis, <b>sin cambio de color</b>', '<b>Leucosis</b>']
    ]}
  ],
  reproductor: [{ t:'Aparato reproductor', nota:'Se evalúa en aves de 18–20 semanas o más: número y aspecto de los folículos, tamaño y mucosa del oviducto, exudado en la luz. En el macho, tamaño y color de los testículos.', filas:[
    ['Regresión ovárica', 'Sin folículos grandes; folículos <b>atrésicos</b> (flácidos, pálidos, de yema acuosa)', 'Fin de ciclo, cambios nutricionales, infecciones, tóxicos, manejo hormonal o ambiental. Algo de atresia es fisiológica: una gallina de 35 semanas funcional tenía 6 folículos grandes y 1 atrésico'],
    ['Oviducto derecho persistente', 'Quiste de líquido claro a la derecha de la cloaca', 'Hallazgo en pollas y adultas'],
    ['Hipoplasia del oviducto', 'Oviducto corto, regiones indistinguibles, a veces ocluido', 'Genética; <b>infección temprana (BI) antes de la madurez</b>'],
    ['Oviducto quístico (hidrópico)', 'Líquido claro; puede ocupar gran parte de la cavidad', 'Las mismas causas que la hipoplasia'],
    ['Ooforitis', 'Folículos congestivos, deformes, hemorrágicos', '<i>Salmonella</i>, <i>E. coli</i>'],
    ['Salpingitis bacteriana', 'Muy exudativa, con <b>masas de fibrina</b> o caseoso en molde del oviducto, restos de yema o huevo', 'Bacterias'],
    ['Salpingitis viral', 'Edema y congestión de la mucosa, exudado turbio o gelatinoso, <b>sin grandes masas de fibrina</b>', '<b>BI</b> en el <b>magno</b> → albumen alterado y cáscara rugosa; <b>adenovirus EDS</b> en el <b>útero</b> → huevo de cáscara blanda'],
    ['Peritonitis por ovulación o postura intraabdominal', 'Fibrina con restos de yema o huevo en las serosas', 'Oviducto malformado (hipoplásico u ocluido), movilidad del oviducto, retroperistaltismo'],
    ['Tumores', 'Más frecuentes en gallinas viejas', '<b>Leiomioma, adenoma, adenocarcinoma</b> (los más comunes); linfomas virales en el ovario; tumores de la granulosa y germinales'],
    ['Orquitis', 'Testículos grandes, irregulares, vascularizados', '<i>E. coli</i>, <i>Pasteurella</i>, <i>Salmonella</i>']
  ]}],
  renal: [{ t:'Riñón', nota:'Evaluar in situ tamaño, color, depósitos y retención de uratos. ⚠️ La autólisis cambia el color del riñón y puede imitar lesión. Distintas enfermedades dan la misma imagen.', filas:[
    ['Agenesia renal', 'Falta un riñón', 'Congénita, sin consecuencia'],
    ['Nefritis', 'Palidez y riñón grande; luego <b>uratos en riñones y uréteres</b>', '<b>BI</b>, influenza, Newcastle; bacterias (erisipela, <i>Streptococcus</i>, <i>Pasteurella</i>)'],
    ['Daño tubular por deshidratación', '<b>Prácticamente igual</b> a la nefritis', 'Falta de agua, fiebre; también <b>Gumboro agudo</b>'],
    ['Nefritis granulomatosa', 'Granulomas', 'Hongos que llegan desde los sacos aéreos'],
    ['Tumores', '—', 'Nefroblastoma; linfomas (Marek, leucosis, reticuloendoteliosis)']
  ]}],
  nervioso: [{ t:'Sistema nervioso', nota:'Los signos nerviosos (incoordinación, pedaleo, parálisis, opistótonos) son orientadores, pero el examen macroscópico casi nunca muestra lesión: el diagnóstico es histológico. Algunos signos se ven también en la agonía o en enfermedades músculo-esqueléticas.', filas:[
    ['Hemorragia cerebral', 'Rara', 'Trauma, infección, necrosis'],
    ['Encefalomalacia', 'Rara vez visible: áreas blancas y hemorragias en casos graves', '<b>Vitamina E y selenio</b> (aves jóvenes), <b>intoxicación por sal</b>; en lóbulos ópticos, septicemia por <i>Enterococcus hirae</i>'],
    ['Encefalitis viral', 'Congestión cerebral; microscópicamente, encefalitis no purulenta', '<b>IA altamente patógena, Newcastle velogénico neurotrópico</b>; <b>encefalomielitis aviar</b> en pollitos de menos de 6 semanas'],
    ['Parálisis flácida transitoria del cuello', 'El ave no levanta el cuello; se recupera en 48–72 h con agua y alimento (a diferencia del botulismo)', '<b>Marek muy virulento (vv o vv+)</b>; se confirma con vasculitis en el encéfalo'],
    ['Encefalitis bacteriana', 'Opistótonos o tortícolis; fibrina o caseoso en el hueso del oído interno', 'Septicemia; <b>otitis</b> (<i>Pasteurella</i>, <i>O. rhinotracheale</i>, <i>Staphylococcus hyicus</i>)'],
    ['Encefalitis granulomatosa', 'Granulomas', '<i>Aspergillus</i>, <i>Ochroconis</i>, <i>M. avium</i>'],
    ['Ciático engrosado', 'Unilateral, con <b>pérdida de estriación</b>; parálisis de pata y ala', '<b>Marek</b> (linfoma); también reticuloendoteliosis'],
    ['Neuritis sin tumor', 'Solo histológica', 'Marek crónico; síndrome de neuropatía periférica (reproductoras livianas de 6–11 semanas); <b>deficiencia de riboflavina</b> (menos de 3 semanas)']
  ]}],
  locomotor: [{ t:'Hueso, músculo y articulaciones', nota:'⚠️ Los signos músculo-esqueléticos se confunden con los nerviosos. Ante postración o parálisis, muestrear músculo, hueso, articulación y nervio. Para ver la mineralización, intentar quebrar el fémur o el tibiotarso: si se dobla sin romperse, hay un problema de calcificación y hay que muestrear la placa de crecimiento.', filas:[
    ['Espondilolistesis', 'Ave «sentada» sobre sus patas', 'Defecto de la 4.ª vértebra torácica'],
    ['Espondilitis', 'Cuerpo vertebral torácico caudal necrótico y agrandado', '<b><i>Enterococcus cecorum</i></b> (broilers, emergente)'],
    ['Deformidades de patas', 'Huesos cortos (perosis), rotación de tibia, varo-valgo', 'Nutricional, metabólica o genética; etiología poco definida'],
    ['Necrosis de la cabeza femoral', 'Cabeza rota con pérdida de hueso', 'Infección bacteriana, casi siempre sistémica. ⚠️ <b>El cartílago que se despega al luxar en la necropsia es un artefacto</b>: comparar varias aves del lote'],
    ['Raquitismo', 'Huesos y pico que se doblan; quilla deformada; rosario raquítico', 'Déficit de <b>Ca, P o vitamina D</b>; pollitos y <b>ponedoras</b> con debilidad y postración'],
    ['Discondroplasia tibial', 'Tapón de cartílago blanco en la tibia proximal', 'Broilers, pavos, patos'],
    ['Atrofia muscular', 'Pectoral reducido', 'Anorexia y pérdida de peso crónicas; juzgar según edad y estirpe'],
    ['Miopatía nutricional o tóxica', 'Bandas pálidas o amarillas en el pectoral; puede no verse a simple vista', '<b>Vitamina E y selenio</b> (nutricional); <b>exceso de ionóforos</b> (tóxica) → histología'],
    ['Enfermedad del músculo verde', 'Pectoral profundo verdoso', 'Necrosis isquémica en estirpes pesadas'],
    ['Necrosis en el sitio de inyección', 'Foco blanquecino o amarillo semisólido, o decoloración', 'Antibióticos o <b>vacunas con adyuvante</b>'],
    ['Hemorragias musculares', 'Muslo', 'Trauma, Gumboro'],
    ['Artritis fibrinopurulenta', 'Articulación hinchada con pus', 'Septicemia (<i>S. aureus</i>, <i>E. coli</i>, <i>Salmonella</i>), <b><i>M. synoviae</i></b>'],
    ['Tenosinovitis', 'Edema y hemorragia de la vaina del gastrocnemio; rotura del tendón; articulación sin cambios', '<b>Reovirus</b>'],
    ['Artropatía amiloide', 'Cápsula llena de material <b>anaranjado</b>', 'Infección bacteriana crónica, sobre todo <b><i>Enterococcus faecalis</i></b>; más frecuente en <b>ponedoras</b>'],
    ['Gota articular', 'Uratos blancos en la articulación', 'Falla renal']
  ]}]
};

// Cómo confirmar: análisis de elección según la sospecha (Atlas, cap. 3).
var ATLAS_CONFIRMAR = [
  ['Marek, leucosis, adenovirus, tuberculosis, LTI o viruela, encefalomielitis o encefalomalacia, aspergilosis, deficiencias, coccidiosis, tenosinovitis, miopatías', 'Histopatología'],
  ['Bacterias u hongos fáciles de aislar (pedir <i>Salmonella</i> expresamente)', 'Bacteriología con antibiograma'],
  ['BI, LTI, viruela, adenovirus, IA, Newcastle (cuando se necesita el virus)', 'Aislamiento viral'],
  ['Mycoplasma, BI, Gumboro, metapneumovirus, LTI, IA, Newcastle, <i>Clostridium</i>, coriza, EDS', 'PCR (separa cepa de campo y vacunal)'],
  ['Cuadro de más de 2 semanas; Gumboro, BI, LTI, Mycoplasma, anemia infecciosa, metapneumovirus, Newcastle', 'Serología']
];

// Matices de muestreo: puntos en que las fuentes no coinciden. Se presentan
// ambas posturas sin imponer una (wiki: necropsia-aviar-tecnica,
// muestreo-laboratorio-aviar y serologia-aviar, «Evidencia contradictoria»).
var ATLAS_MATICES = [
  ['¿Aves vivas sacrificadas o recién muertas?', 'El Atlas prefiere aves vivas con signos representativos, sacrificadas y abiertas de inmediato: la autólisis es rápida y el intestino no se puede evaluar 4 h post mortem (el Atlas no cita un estudio para esa cifra). Crespo y Shivaprasad aceptan aves recién muertas si solo hay mortalidad, y congelar el cadáver solo si llegará más de 5 días después. Para seguir las causas de muerte a lo largo del ciclo se usan muertas congeladas por tandas. Responden a preguntas distintas: buscar el agente de un cuadro activo o monitorear de qué mueren.'],
  ['Muestras para aislamiento viral: ¿refrigeradas o congeladas?', 'Crespo y Shivaprasad mandan hisopo o tejido en medio viral congelado. El Atlas reconoce que congelar conserva mejor, pero advierte que −20 °C a veces no basta y prefiere refrigerado con envío rápido. Si el envío tarda, preguntar al laboratorio.'],
  ['Hisopo para PCR: ¿seco o en BHI?', 'Crespo y Shivaprasad usan hisopo de poliéster en BHI; el Atlas, seco y sin medio. Ninguna fuente compara ambos: seguir lo que pida el laboratorio que procesa.'],
  ['¿Cuántos sueros?', 'El Atlas pide un mínimo de 20 en broilers y 30 en reproductoras o ponedoras, y nunca menos de 10. IDEXX pide 23 para enfermedades virales y no interpreta bajo 18; Swayne pide 30 o más para Gumboro. Coinciden en que 30 alcanza en ponedoras; difieren en el piso. Sobre congelar: el Atlas dice no congelar, mientras Crespo y Shivaprasad congelan el suero si pasan más de 5 días.']
];
var FUENTE_MATICES = 'Majó y Dolz 2019 (Atlas of Avian Necropsy); Crespo y Shivaprasad 2021; IDEXX / Szeleszczuk 2023; Swayne 2020.';

function htmlAtlasGrupos(grupos){
  return grupos.map(function(g){
    return (grupos.length > 1 ? '<div class="organo-t" style="margin-top:10px">' + g.t + '</div>' : '') +
      '<p class="atlas-nota">' + g.nota + '</p><div class="atlas">' +
      g.filas.map(function(f){
        return '<div class="atlas-fila"><b>' + f[0] + '</b>' + (f[1] && f[1] !== '—' ? '<span class="atlas-asp">' + f[1] + '</span>' : '') +
          '<span class="atlas-causa">→ ' + f[2] + '</span></div>';
      }).join('') + '</div>';
  }).join('');
}
function htmlAtlasSistema(k){
  var g = LESIONES_ATLAS[k]; if (!g) return '';
  return '<details class="dif atlas-dif"><summary>🔎 Diferenciales por lesión (Atlas)</summary>' +
    '<p class="atlas-nota">' + ATLAS_INTRO + '</p>' + htmlAtlasGrupos(g) +
    '<p class="atlas-fuente">Fuente: ' + FUENTE_ATLAS + '</p></details>';
}
function htmlAtlasConfirmar(){
  return '<table class="atlas-tabla"><thead><tr><th>Si se sospecha…</th><th>Análisis de elección</th></tr></thead><tbody>' +
    ATLAS_CONFIRMAR.map(function(r){ return '<tr><td>' + r[0] + '</td><td><b>' + r[1] + '</b></td></tr>'; }).join('') + '</tbody></table>' +
    '<p class="atlas-fuente">Fuente: ' + FUENTE_ATLAS + '</p>' +
    '<div class="organo-t" style="margin-top:12px">Matices de muestreo (las fuentes no coinciden)</div><ul class="dif-lista">' +
    ATLAS_MATICES.map(function(m){ return '<li><b>' + m[0] + '</b> ' + m[1] + '</li>'; }).join('') + '</ul>' +
    '<p class="atlas-fuente">Fuentes: ' + FUENTE_MATICES + '</p>';
}
