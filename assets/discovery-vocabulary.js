/* Shared controlled vocabulary for public source and product discovery.
   Themes classify phenomena/processes; technologies classify observation,
   data infrastructure and access mechanisms. Keep these dimensions separate. */
(() => {
  const phenomena = [
    {key:"clima",label:"Clima e atmosfera",terms:["clima","climate","mudanças climáticas","mudancas climaticas","climate change","temperatura","temperature","precipitação","precipitacao","precipitation","chuva","rainfall","meteorologia","meteorology","atmosfera","atmosphere","seca","drought","ilha de calor","heat island"]},
    {key:"agua",label:"Água e hidrologia",terms:["água","agua","water","hidrologia","hydrology","bacia hidrográfica","bacia hidrografica","watershed","rio","river","streamflow","vazão","vazao","água subterrânea","agua subterranea","groundwater","water balance","estresse hídrico","estresse hidrico","water stress"]},
    {key:"carbono",label:"Carbono e ciclos biogeoquímicos",terms:["carbono","carbon","carbon stock","carbon stocks","carbon cycle","ciclo do carbono","emissão","emissao","emissões","emissions","co2","ch4","gases de efeito estufa","greenhouse gas","organic carbon","carbono orgânico","carbono organico","soil organic carbon"]},
    {key:"solos",label:"Solos e processos edáficos",terms:["solo","solos","soil","soils","pedologia","pedology","erosão","erosao","erosion","fertilidade do solo","soil fertility","soil properties","soil moisture","soil profile"]},
    {key:"uso_cobertura",label:"Uso e cobertura da terra",terms:["uso da terra","land use","land-use","cobertura da terra","cobertura do solo","land cover","lulc","desmatamento","deforestation","forest loss","land change","mudança de uso","mudanca de uso","mudança de cobertura","mudanca de cobertura"]},
    {key:"vegetacao_ecossistemas",label:"Vegetação e dinâmica de ecossistemas",terms:["vegetação","vegetacao","vegetation","floresta","forest","forestry","biomassa","biomass","aboveground biomass","ecossistema","ecosystem","savanna","cerrado","grassland","pastagem nativa","restauração","restauracao","restoration","regeneração","regeneracao","regrowth","secondary vegetation","canopy","dossel"]},
    {key:"biodiversidade",label:"Biodiversidade e conservação",terms:["biodiversidade","biodiversity","species","espécies","especies","occurrence","ocorrência","ocorrencia","conservação","conservacao","conservation","fauna","flora","habitat","taxonomic","taxon"]},
    {key:"fogo_disturbios",label:"Fogo e distúrbios ambientais",terms:["fogo","fire","wildfire","burned area","área queimada","area queimada","hotspot","queimada","distúrbio","disturbio","disturbance"]},
    {key:"agricultura",label:"Agricultura e sistemas agropecuários",terms:["agriculture","agricultura","livestock","pecuária","pecuaria","pasture","pastagem","crop","cultura agrícola","cultura agricola","agroforestry","agrofloresta","irrigation","irrigação","irrigacao"]},
    {key:"territorio",label:"Dinâmicas territoriais e socioambientais",terms:["population","população","populacao","demography","demografia","socioeconomic","socioeconômico","socioeconomico","território","territorio","governance","governança","governanca","rural property","imóvel rural","imovel rural","land tenure","financiamento público","financiamento publico","public finance","public policy","políticas públicas","politicas publicas","municipal indicator","indicador municipal"]},
    {key:"geociencias",label:"Geologia e geomorfologia",terms:["geology","geologia","geomorphology","geomorfologia","topography","topografia","elevation","elevação","elevacao","terrain","relevo"]},
    {key:"oceanos",label:"Oceanos e ambientes costeiros",terms:["ocean","oceano","marine","marinho","coastal","costeiro","sea","maré","mare","coral","oceanography","oceanografia"]},
    {key:"saude_ambiental",label:"Saúde ambiental e epidemiologia",terms:["health","saúde","saude","epidemiology","epidemiologia","environmental health","saúde ambiental","saude ambiental","disease ecology","ecologia de doenças","ecologia de doencas"]}
  ];
  const technologies = [
    {key:"sensoriamento_remoto",label:"Sensoriamento remoto e satélites",terms:["sensoriamento remoto","remote sensing","satélite","satelite","satellite","landsat","sentinel","modis","avhrr","earth observation","observação da terra","observacao da terra","lidar","radar","synthetic aperture radar","drone","uav","multispectral","multiespectral","thermal infrared","infravermelho termal"]},
    {key:"geoinformacao_sig",label:"SIG e serviços geoespaciais",terms:["geoinformação","geoinformacao","geospatial","geoespacial","gis","sig","wms","wfs","wcs","ogc","geoserver","shapefile","geopackage","geojson","geotiff","cartografia","cartography","geodatabase","geodados","spatial data infrastructure","infraestrutura de dados espaciais","iede","mg limites"]},
    {key:"api_servicos_web",label:"APIs e serviços web",terms:["api","rest","stac","ogc api","web service","serviço web","servico web","endpoint","graphql","http api","wfs","wms","wcs"]},
    {key:"nuvem_analitica",label:"Processamento em nuvem e plataformas analíticas",terms:["google earth engine","earth engine","gee","cloud computing","computação em nuvem","computacao em nuvem","nuvem","power bi","bigquery","colab","jupyter","databricks","spark","processing platform","plataforma de processamento"]},
    {key:"redes_observacao",label:"Redes e observatórios de monitoramento",terms:["estação meteorológica","estacao meteorologica","meteorological station","flux tower","eddy covariance","ameriflux","fluxnet","sensor network","rede de sensores","monitoramento in situ","monitoramento in-situ","observatório","observatorio","observatory"]},
    {key:"catalogos_repositorios",label:"Catálogos e repositórios digitais",terms:["data catalog","catálogo de dados","catalogo de dados","repositório","repositorio","repository","data portal","portal de dados","dados abertos","open data","dataverse","zenodo","pangaea","gbif","sistema de informações","sistema de informacoes","database","banco de dados"]}
  ];
  window.VitrineDiscoveryVocabulary = Object.freeze({
    version:"1.0.0",
    classificationPrinciple:"phenomenon_process_separate_from_research_area_and_technology",
    phenomena:Object.freeze(phenomena.map(x=>Object.freeze({...x,terms:Object.freeze(x.terms)}))),
    technologies:Object.freeze(technologies.map(x=>Object.freeze({...x,terms:Object.freeze(x.terms)})))
  });
})();