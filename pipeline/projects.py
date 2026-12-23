"""Metro lines that are planned but not built, which OSM has no routes or stations for.
Each set is drawn as its own network (`projects` in regions.py), with its own toggle.

A line lists its stations in order: (name, (lon, lat)), or (name, None) for an open or
building station it starts from or passes (its position then comes from OSM). Its track
is the GeoJSON line in pipeline/ named `path`, or the OSM `railway=proposed` way(s) named
`track`, cut at its first and last stations, or, without either, a smooth curve through
the stations. `km` is the official length.
`status` says how far along it is (the page explains each).

Metro do Porto 3.0 (Metro do Porto, October 2023: https://www.metrodoporto.pt/pages/630?news_id=488).
Stations are placed as follows:
- Gondomar II (Linha LJ Dragão - Souto): from the Estudo Prévio in public consultation
  (participa.pt, Aug-Sep 2026; favourable environmental decision announced Dec 2026). OSM's proposed `Linha de Gondomar` follows the same
  alignment (median 5 m from the track here, at most 62 m), but track and stations are taken
  from the study itself, from its general plan (P-PR-LJ-2800-PG-DS-AYG-M02101-01), a vector PDF drawn in
  PT-TM06, north up, at 1:10,000 (its five sports pitches match OSM within 11 m). Stations
  are the centres of its station markers; the track (tracks/gondomar_lj.geojson) is the centre
  line of its intervention corridor, from PK 10+000, where the line leaves lines A/B/E/F by the
  Estádio do Dragão, to past Souto (6.93 km; officially 6.9 km), bent locally through the
  stations, which it otherwise passes within 17 m. Checked against the PKs of the Relatório
  Síntese (EIA, alternative 1): São Roque, Cerco and Parque Oriental lie within 5 m of their
  PK along the track, the stations after Lagoa about 45 m further (the corridor widens at
  stations). The plan draws alternative 1 (a tunnel between Parque Oriental and Lagoa); the
  study also has alternative 2, on the surface there and 117 m longer.
- ISMAI-Muro (Trofa): the EIA of Linha LT ISMAI - Paradela (participa.pt, Aug-Oct 2026;
  SIAIA AIA 3950) has light rail from ISMAI to Muro (3.1 km, stations Ribela and Muro) and a
  BRT from Muro to the Trofa interchange, left out here. OSM's track matches the Estudo
  Prévio's general plan (P-PR-LT-1100-PG-DS-AYG-G02100-00, PT-TM06, 1:15,000: median 2 m)
  and its chainages (it crosses Rua de Ferronho, PK 10+460, 454 m from its start), so the
  stations are set on it at the middle of their platforms by the Relatório Síntese's PKs:
  Ribela 10+466 - 10+536, just past the level crossing with Rua de Ferronho, and Muro
  12+906 - 12+976, the old CP station.
- São Mamede and Maia II have no published study of their own yet, but the EIA of the Porto
  (Campanhã) - Braga high-speed line (Infraestruturas de Portugal; participa.pt, 18 Dec
  2026 - 1 Feb 2027; SIAIA AIA3973) maps them among its constraints, from the drawings that
  Metro do Porto (network map, April 2024) and Maia council sent to its authors. Track and stations
  are taken from its Google Earth file (Condicionantes-Lt1A.kmz, folder MetroPorto), which
  draws them without names. The names are those of Metro do Porto's 2023 list, in order: the
  counts match, and those named after a street or place lie by it.
  - São Mamede (IPO II - Estádio do Mar, officially 6.55 km): layer RedeMetroPorto,
    `LINHA_SMAMEDE_ESTAC_V2` (tracks/sao_mamede.geojson, 6.72 km). It starts 0.7 km before IPO II,
    by line D towards Pólo Universitário; only the part between stations is drawn. IPO II is
    nearer Hospital São João here than on the 2023 map. OSM's track is the same (median 7 m)
    but for that start.
  - Maia II, metro option (Roberto Frias - Os Verdes II, 13.01 km, 16 stations): layers
    LinhaMaia_II_PE and LinhaMaia_II_Estacao_PE (tracks/maia_ii.geojson, 13.00 km). Its stations
    lie on the line. The layer also has alternatives between Gueifães and Chantre (two, with
    other sites for Maninhos and Catassol) and at Parque Maia, left out. OSM's track is close
    (median 17 m) but up to 230 m away by Ponte de Moreira. A metroBus option (14.3 km, 18
    stops) is also studied; in May 2026 Maia council preferred light rail.
  The same folder has Metro do Porto's 2024 design for the Rosa line on to Roberto Frias and
  Campanhã (`LINHA_CIRCULAR_V4`), not used: the PMUS below is newer, adds a station (Conde
  Ferreira) and puts others up to 300 m away. Its Gondomar and Trofa lines are older than the
  studies used here.

PMUS do Porto (Plano de Mobilidade Urbana Sustentável, Câmara Municipal do Porto / OPT,
public consultation Sep-Nov 2026: https://mobilidade.cm-porto.pt/destaque/pmus-discussao-publica),
action TP.08 "Expansão da rede de Metro" (PMUS Medidas, pp. 100-102, and Fig. 57). Its
stations are read off Fig. 57, a map in ETRS89/PT-TM06, georeferenced on 28 open stations
drawn on it (median error 13 m). The plan names every station but those of the Galiza -
Estádio do Dragão study, named here after what the plan says they serve (Rua de Cedofeita,
Jardim Paulo Vallada).

The PMUS covers only Porto: its Campo Alegre line stops at Anémona (Praça Cidade do
Salvador), "at the gates of Matosinhos". Beyond it the line follows Metro do Porto's own
design of the Campo Alegre line (Estudo Prévio and EIA, January 2009, SIAIA AIA2063:
Matosinhos Sul - São Bento), the only plan for the Matosinhos side: on the surface along Rua
de Brito Capelo from Praça Cidade do Salvador to a Matosinhos Sul II station on that street,
linked to line A at Matosinhos Sul. No newer plan for it was found (Matosinhos's own project
there is a metroBus).
"""

PROJECTS = {
    "metro_3_0": [
        {"ref": "GO", "name": "Linha de Gondomar II", "colour": "#B8962E", "path": "tracks/gondomar_lj.geojson", "km": 6.9,
         "status": "eia_approved", "stations": [
             ("Estádio do Dragão", None),
             ("São Roque", (-8.5744, 41.16151)),
             ("Cerco", (-8.57199, 41.15851)),
             ("Parque Oriental", (-8.56654, 41.15482)),
             ("Lagoa", (-8.55664, 41.14609)),
             ("Valbom", (-8.552, 41.14024)),
             ("Hospital Fernando Pessoa", (-8.54336, 41.14257)),
             ("Cosme Ferreira Castro", (-8.53873, 41.13897)),
             ("Oliveira Martins", (-8.53511, 41.13599)),
             ("Souto", (-8.53035, 41.13631)),
         ]},
        {"ref": "TR", "name": "Linha ISMAI – Muro – Trofa", "colour": "#8BC63E", "track": "Linha da Trofa", "km": 3.1,
         "status": "eia_trofa", "stations": [
             ("ISMAI", None),
             ("Ribela", (-8.61095, 41.27636)),
             ("Muro", (-8.60058, 41.29615)),
         ]},
        {"ref": "SM", "name": "Linha de São Mamede", "colour": "#A0522D", "path": "tracks/sao_mamede.geojson", "km": 6.55,
         "status": "studies", "stations": [
             ("IPO II", (-8.60376, 41.18338)),
             ("ISCAP", (-8.60123, 41.18846)),
             ("S. Mamede", (-8.61139, 41.18985)),
             ("Pedra Verde", (-8.62003, 41.19057)),
             ("Elaine Sanceau", (-8.63079, 41.19062)),
             ("Xanana Gusmão", (-8.63797, 41.19011)),
             ("S. Gens", (-8.64571, 41.18889)),
             ("Senhora da Hora II", (-8.65426, 41.18766)),
             ("Estádio do Mar", None),
         ]},
        {"ref": "M2", "name": "Linha da Maia II", "colour": "#13959E", "path": "tracks/maia_ii.geojson", "km": 13.01,
         "status": "studies_mode", "stations": [
             ("Roberto Frias", (-8.59958, 41.17705)),
             ("HSJ II", (-8.59758, 41.18146)),
             ("Pedrouços", (-8.58961, 41.18433)),
             ("Giesta", (-8.58776, 41.18815)),
             ("São Gemil", (-8.5844, 41.19436)),
             ("Caverneira", (-8.58255, 41.19977)),
             ("Águas Santas", (-8.58088, 41.20804)),
             ("Milheirós", (-8.59306, 41.21451)),
             ("Gueifães", (-8.60171, 41.21968)),
             ("Maninhos", (-8.60842, 41.2234)),
             ("Catassol", (-8.61214, 41.22594)),
             ("Chantre", (-8.61949, 41.22622)),
             ("Parque Maia II", (-8.62615, 41.22897)),
             ("Espido", (-8.63819, 41.23466)),
             ("Ponte de Moreira", (-8.64419, 41.23868)),
             ("Os Verdes II", (-8.65817, 41.23924)),
         ]},
    ],
    "pmus": [
        # To build within the plan (5-10 years).
        {"ref": "CA", "name": "Linha do Campo Alegre", "colour": "#6F6F6F", "km": 7.4, "status": "pmus_build",
         "note": "matosinhos_2009", "stations": [
            ("Galiza", None),
            ("Campo Alegre", None),
            ("Jardim Botânico", (-8.64189, 41.15341)),
            ("Lordelo do Ouro", (-8.64985, 41.15393)),
            ("Fluvial", (-8.65838, 41.15054)),
            ("Pasteleira", (-8.66631, 41.15098)),
            ("Império", (-8.67269, 41.15495)),
            ("Molhe", (-8.67902, 41.16108)),
            ("Parque da Cidade", (-8.68414, 41.16691)),
            ("Anémona", (-8.68827, 41.17328)),
            # Matosinhos: Metro do Porto's 2009 design (6.7 km to Anémona + 0.7 km)
            ("Matosinhos Sul II", (-8.68905, 41.1793)),
        ]},
        # Rosa extension: designs to be developed within the plan, in two phases.
        {"ref": "G1", "name": "Linha Rosa: Casa da Música – Roberto Frias", "colour": "#F48FB8", "km": 3.3,
         "status": "pmus_design", "stations": [
             ("Casa da Música", None),
             ("Carvalhido", (-8.62679, 41.16593)),
             ("Arca de Água", (-8.61984, 41.16849)),
             ("Nove de Abril", (-8.61203, 41.17215)),
             ("Pólo Universitário", None),
             ("Roberto Frias", (-8.5984, 41.17677)),
         ]},
        {"ref": "G2", "name": "Linha Rosa: Roberto Frias – Campanhã", "colour": "#F48FB8", "km": 3.5,
         "status": "pmus_design", "stations": [
             ("Roberto Frias", (-8.5984, 41.17677)),
             ("Igreja da Areosa", (-8.59015, 41.17508)),
             ("Conde Ferreira", (-8.58893, 41.16989)),
             ("Antas", (-8.59141, 41.16225)),
             ("Praça das Flores", (-8.59012, 41.1559)),
             ("Campanhã", None),
         ]},
        # Preliminary studies: closing the Rosa ring, Rubi to the north, Campo Alegre east.
        {"ref": "G3", "name": "Linha Rosa: Campanhã – São Bento", "colour": "#F48FB8", "km": 2.4,
         "status": "pmus_study", "stations": [
             ("Campanhã", None),
             ("Campo 24 de Agosto", None),
             ("Batalha", (-8.60346, 41.146)),
             ("São Bento", None),
         ]},
        {"ref": "H1", "name": "Linha Rubi: Casa da Música – Monte dos Burgos", "colour": "#9E1A4F",
         "status": "pmus_study", "stations": [
             ("Casa da Música", None),
             ("Carvalhido", (-8.62679, 41.16593)),
             ("Santa Luzia", (-8.626, 41.17435)),
             ("Monte dos Burgos", (-8.62854, 41.17965)),
         ]},
        {"ref": "CA2", "name": "Linha do Campo Alegre: Galiza – Estádio do Dragão", "colour": "#6F6F6F",
         "status": "pmus_study_gondomar", "stations": [
             ("Galiza", None),
             ("Cedofeita", (-8.61824, 41.15191)),
             ("Trindade", None),
             ("Paulo Vallada", (-8.59689, 41.15381)),
             ("Praça das Flores", (-8.59012, 41.1559)),
             ("Estádio do Dragão", None),
         ]},
    ],
}
