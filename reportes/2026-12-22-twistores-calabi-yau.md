# Bitácora de avances · Twistores y Calabi–Yau

Fechas de Ecuador continental. Se registran resultados matemáticos y sus límites; no se afirma novedad bibliográfica ni equivalencia física.

## 2026-12-19 · El conifold de la incidencia marcada

Para una recta twistorial $C\simeq\mathbb P^1$ con normal $\mathcal O(1)^{\oplus2}$, fijar el punto de incidencia fuerza a las deformaciones a anularse en él. El núcleo de evaluación de las secciones de $\mathcal O(1)^{\oplus2}$, al variar el punto marcado sobre (C), es $\mathcal O(-1)^{\oplus2}$. Esto da el normal de la curva excepcional en el espacio de incidencia marcada. La negatividad y la anulación de los grupos de vecindad identifican su germen con la sección cero del normal. Al olvidar la marca se obtiene localmente la pequeña resolución del nodo ordinario. No es una equivalencia con todo el espacio twistor. Referencia: [Gong–Stolovitch](https://arxiv.org/abs/2209.11676).

## 2026-12-20 · Qué conserva el conifold y cómo preservar la familia entera

Una sola incidencia marcada tiene la misma forma local en los modelos plano y curvo; no determina la curvatura. La familia indexada de conos sí conserva la estructura conforme compleja. Para el espacio de banderas (Z=F(1,2;3)), tomar el fibrado de rectas $P=\mathbb P_Z(\mathcal O\oplus K_Z)$ y una doble cubierta ramificada en (a^4+gb^4=0), con $g\in H^0(Z,K_Z^{-4})$ de divisor liso. Como $K_P=\mathcal O_P(-2)$, la cubierta es Calabi–Yau; la rama evita la sección (b=0). Su preimagen se escinde en dos copias del germen de la sección cero de (K_Z), conservando la familia en cada copia. Es una construcción en dimensión cuatro, no una equivalencia en dimensión tres. Referencia para la geometría del modelo curvo: [Altavilla–Ballico–Brambilla–Salamon](https://arxiv.org/abs/2112.11100).

## 2026-12-21 · Realidad, topología y deformaciones del Calabi–Yau de dimensión cuatro

- **Realidad euclídea.** En la familia (u²=a⁴+gb⁴), un levantamiento de la involución antiholomorfa del espacio de banderas, sobre la base, existe si y solo si el divisor de ceros de (g) es invariante. Ese divisor es precisamente el lugar de fibras elípticas singulares. El valor constante (j=1728) fuera de él no detecta la obstrucción.
- **Topología y holonomía.** La sección mata los lazos de la base y un entorno de una fibra formada por dos esferas tangentes mata los lazos de la fibra elíptica. Se obtiene grupo fundamental trivial. Por adjunción, el divisor singular de la base tiene Euler 2400 y la fibra singular tiene Euler 3: el cuatrofold tiene Euler 7200. La holonomía es SU(4). El cociente por el levantamiento libre admite una estructura Spin(7) paralela, pero no holonomía plena Spin(7).
- **Estabilidad.** El término impar del empuje tangente es Ω³ del fibrado proyectivo y no aporta H¹. Las 1224 direcciones de rama menos 36 automorfismos infinitesimales dan 1188 direcciones efectivas. Toda deformación compleja suficientemente pequeña proviene de variar la rama y conserva los dos gérmenes de bandera. Esto no preserva automáticamente la involución real.

## 2026-12-21 · Contracción de la bandera e información recuperable

- **Rigidez.** Contraer la sección con normal (K_Z) produce el cono polarizado por $-K_Z=\mathcal O(2,2)$. La anulación de los grupos tangentes en los grados pares da (T¹=0). En contraste, la media polarización $\mathcal O(1,1)$ produce el cono de matrices de rango uno y traza cero, que se suaviza variando la traza. El cociente de esta familia por el cambio de signo no suaviza el cono original: su fibra central contiene nilpotentes.
- **No hay resolución pequeña lisa.** La bandera excepcional tiene discrepancia cero; en una resolución pequeña lisa tendría centro de codimensión al menos dos y discrepancia positiva. La conclusión es local y no afirma contracción global en cualquier compactificación.
- **Reconstrucción compleja, no real.** El cono tangente proyectivizado recupera la bandera polarizada; sus curvas racionales lisas de grado cuatro recuperan la familia compleja. Dos formas hermitianas, una definida y otra de firma (2,1), inducen realidades distintas sobre el mismo cono complejo. Para el segundo caso, en la región de líneas positivas aparece firma neutra (2,2), no lorentziana.

## 2026-12-22 · Componente de Hilbert de una doble cubierta óctica

Sea $\pi:X\to\mathbb P^3$ la doble cubierta ramificada sobre una óctica lisa. El pullback de la familia universal de rectas es plano y define $\mathrm{Gr}(2,4)\to\mathrm{Hilb}(X)$. Para $C_L=\pi^{-1}(L)$, el normal es el pullback de $\mathcal O_L(1)^{\oplus2}$, aun si (C_L) es no reducida. Por la fórmula de proyección, sus secciones se calculan en $\mathcal O_L(1)^{\oplus2}\oplus\mathcal O_L(-3)^{\oplus2}$: exactamente cuatro, todas procedentes de mover (L).

Por planitud fiel se recupera (L), así que el mapa propio es geométricamente inyectivo y la imagen tiene dimensión cuatro. La dimensión tangente cuatro implica lisura en la imagen. La diferencial es un isomorfismo, y el mapa propio étale de grado uno identifica toda una componente conexa. Dos levantamientos se cortan si y solo si las rectas se cortan; el punto común tiene dos preimágenes reducidas fuera de la rama y una de longitud dos sobre ella. En la óctica de Fermat, los controles se obtienen restringiendo la ecuación a líneas donde vale (s^8+t^8), (t^8) o cero. Referencia de la técnica: [inmersiones regulares y cambio de base plano](https://stacks.math.columbia.edu/tag/0638).

## 2026-12-22 · Extensión al modelo twistor curvo

En (Z=F(1,2;3)), sean $A=\mathcal O(1,0)$, $B=\mathcal O(0,1)$. Para $(q,m)\in\mathbb P^2\times(\mathbb P^2)^\vee$, la curva (C(q,m)) viene dada por $p\in m,\ q\in\ell,\ p\in\ell$. Es una intersección completa de divisores de clases (A,B). En el producto de las dos rectas proyectivas, la última condición tiene bidegrado $(1,1)$; es una curva lisa si $q\notin m$ y dos rectas cruzadas si $q\in m$. Esto da una familia plana.

En la [doble cubierta Calabi–Yau](https://arxiv.org/abs/1412.8000) de (Z), ramificada en un divisor liso de (|-2K_Z|), se repite el argumento de Hilbert. El empuje del normal contiene $A|_C\oplus B|_C$ y sus dos giros por $K_Z|_C$. Los primeros dan dos secciones cada uno (también en el borde, igualando valores en el nodo); los giros son negativos sobre todos los componentes. La diferencial recoge independientemente las dos direcciones para mover (q) y las dos para mover (m). Los parámetros se recuperan por las proyecciones de (C); propio, tangente de dimensión cuatro y étale de grado uno dan una componente $\mathbb P^2\times(\mathbb P^2)^\vee$. La incidencia se conserva por pullback. Los levantamientos genéricos son de género tres, no rectas de Penrose.

**Método y siguiente pregunta.** Incluir los casos límite permitió sustituir una prueba exclusiva para curvas lisas por una afirmación sobre toda la componente. Queda por distinguir qué puede reconstruirse con la familia universal y qué puede reconstruirse usando solo la relación de intersección entre curvas.

