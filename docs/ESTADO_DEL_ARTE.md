# Qué se ha hecho ya: simulaciones de sociedades con agentes e IA

Revisión del 19-11-2026. Las fichas marcadas (★) se han comprobado en la fuente enlazada; las marcadas (m) son clásicos citados de memoria y la fábrica debe verificar la referencia exacta antes de imprimir.

## A. La IA diseña los impuestos
- ★ **The AI Economist** (Zheng, Trott, Srinivasa, Parkes, Socher; Science Advances 2022). Aprendizaje por refuerzo a dos niveles: los agentes aprenden a trabajar y comerciar y un planificador aprende el impuesto. Sus políticas ponen un tipo máximo más alto y más subsidio neto a rentas bajas que las de referencia. https://arxiv.org/abs/2004.13332 · https://pmc.ncbi.nlm.nih.gov/articles/PMC9067926
- ★ **Democratic AI** (Koster et al., DeepMind; Nature Human Behaviour 2022). Una IA diseña un mecanismo de redistribución en un juego de bienes públicos con miles de personas reales; gana la votación mayoritaria frente a alternativas igualitaria, libertaria y liberal-igualitaria. https://doi.org/10.1038/s41562-022-01383-x
- ★ **LLM Economist** (Karten et al., Princeton; 2025). Trabajadores LLM con perfiles calibrados con el censo de EE. UU.; un planificador LLM propone tramos de impuestos; incluye votación periódica de los agentes. https://arxiv.org/abs/2507.15815

## B. Sociedades de agentes con modelos de lenguaje
- ★ **EconAgent** (Li et al., ACL 2024). Hogares LLM que deciden trabajo y consumo en una macroeconomía con política fiscal y monetaria. https://arxiv.org/abs/2310.10436
- ★ **AgentSociety** (Piao et al., Tsinghua; 2025). Más de 10 000 agentes; experimentos de polarización, mensajes incendiarios, renta básica universal y huracanes. https://arxiv.org/abs/2502.08691
- ★ **Project Sid** (Altera, 2024). De 10 a más de 1000 agentes en Minecraft que se especializan, siguen y cambian reglas colectivas y transmiten cultura y religión. https://arxiv.org/abs/2411.00114
- ★ **GovSim** (Piatti et al., NeurIPS 2024). Agentes LLM que comparten un recurso común; casi todos los modelos lo agotan; la comunicación y el razonamiento «¿y si todos hicieran lo mismo?» mejoran la sostenibilidad. https://arxiv.org/abs/2404.16698

## C. Modelos de reglas sobre riqueza, oligarquía y colapso
- ★ **Modelo del mercadillo (yard-sale)** (Chakraborti 2002; Boghosian et al.). Intercambios justos al azar concentran toda la riqueza en un agente si no hay redistribución; la oligarquía aparece como una transición de fase. https://arxiv.org/abs/1511.00770 · https://www.scientificamerican.com/article/is-inequality-inevitable/
- ★ **OLIGO** (2013). Modelo multiagente de oligarquía: votantes, partidos y oligarcas que donan. https://arxiv.org/abs/1310.7134
- ★ **HANDY** (Motesharrei, Rivas, Kalnay; Ecological Economics 2014). Élites, plebeyos, naturaleza y riqueza: colapso por sobreexplotación o por desigualdad. Los autores insisten en que no es un modelo de predicción. https://doi.org/10.1016/j.ecolecon.2014.02.014
- (m) Sugarscape (Epstein y Axtell, 1996); segregación de Schelling (1971); Meltzer y Richard (1981) sobre el votante mediano y el tamaño del Estado; teoría del selectorado (Bueno de Mesquita et al., 2003); Acemoglu y Robinson, instituciones extractivas e inclusivas; Piketty, r > g; Turchin, cliodinámica.

## D. La evidencia empírica sobre dinero y política
- ★ **Gilens y Page (2014)**, «Testing Theories of American Politics», 1779 decisiones de política en EE. UU.: influencia apreciable de élites económicas y grupos empresariales y casi nula del ciudadano medio. https://doi.org/10.1017/S1537592714001595
- ★ **Crítica de Bashir (2015)**: el modelo explica poca varianza y las preferencias de ricos y clase media suelen coincidir. https://doi.org/10.1177/2053168015608896
El libro debe presentar ambas.

## E. Dónde está el hueco
En lo revisado, cada trabajo cubre una pieza: impuestos óptimos (A), conducta verosímil (B) o un mecanismo aislado (C). No he encontrado un trabajo, ni un libro de divulgación, que ponga en el mismo simulador formas de gobierno, peso del dinero en el voto, monopolios, materias primas y varios países, y lo cuente con simulaciones reproducibles por el lector. No es prueba de que no exista: la fábrica debe repetir la búsqueda antes de afirmarlo en la contracubierta.
