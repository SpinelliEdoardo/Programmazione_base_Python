# ROADMAP LUTECH — Preparazione Intensiva allo Stage (27/11/2026 → 11/01/2027)

**Obiettivo non negoziabile:** iniziare lo stage in **Lutech** l'**11/01/2027** con autonomia reale di programmazione Python, basi solide di Machine Learning / Deep Learning e padronanza ingegneristica di LLM/Agenti AI, per convertire lo stage in assunzione.

---

## 1. Setup Operativo e Convenzioni

- **Cartella di lavoro dedicata:** tutti i nuovi notebook e progetti vivono in `antigravity/modulo_XX/` per restare separati dal materiale storico ITS.
- **Ambiente virtuale unico:** `.venv/` nella root del workspace, registrato come kernel Jupyter **`lutech_prep`** (`Python 3.13.5`). Tutti i notebook in `antigravity/` usano questo kernel per evitare conflitti di dipendenze (come il `ValueError: numpy.dtype size changed` osservato nei notebook ITS).
- **Riferimenti di studio:** utilizziamo i file, le lezioni, gli esercizi e gli esami già presenti nel workspace. *(Se in futuro aggiungerai manuali PDF in una cartella `libri/`, li integreremo con capitoli e pagine esatte nei moduli successivi.)*
- **Ritmo target (calibrato su 45 giorni):** ~**2–3 ore/giorno** nei feriali e ~**4–5 ore/giorno** nel weekend (**~18–20 ore/settimana**, ~115 ore totali). Ogni modulo prevede ~70% pratica attiva (esercizi, debugging, test, progettino) e ~30% teoria mirata.
- **Regola di avanzamento (Tech Lead Gate):** nessun modulo è "chiuso" finché non hai completato **tutti** gli esercizi e il `PROGETTO_MODULO_XX.ipynb` e non hai superato la **Code Review** su sintassi, edge case, leggibilità e test.

---

## 2. Mappa dei 6 Moduli (Pilastro A + Pilastro B in Parallelo)

| Modulo | Finestra Date | Pilastro A — Ingegneria & Sintassi Python | Pilastro B — Percorso AI | Progetto di Fine Modulo |
| :--- | :--- | :--- | :--- | :--- |
| **Modulo 1** | **27 Nov – 04 Dic 2026** | Python Core solido (`print` vs `return`, flusso, edge case), collezioni, comprehension, funzioni pure con type hint & docstring, `try/except`, `.venv`, primi test `assert`/`pytest` | **NumPy Internals:** memoria contigua, `dtype`, view vs copy, slicing vs fancy indexing, masking, broadcasting, vettorizzazione e benchmark | `antigravity/modulo_01/PROGETTO_MODULO_01.ipynb` |
| **Modulo 2** | **05 Dic – 12 Dic 2026** | OOP moderna (`@dataclass`, `@property`, incapsulamento, composizione vs ereditarietà, `ABC`/`Protocol`), `pathlib`, `json`/`csv`, context manager, `logging`, unit test `pytest` | **Pandas & EDA rigorosa:** `loc`/`iloc`, zero chained indexing, `groupby`/`merge`/`pivot_table`, gestione `NaN`, datetime, cleaning pipeline (fix su `titanic_exercises.py`) | `antigravity/modulo_02/PROGETTO_MODULO_02.ipynb` |
| **Modulo 3** | **13 Dic – 20 Dic 2026** | Iteratori, generatori (`yield`), `*args`/`**kwargs`, decoratori (timing/retry), Pydantic per validazione schemi, struttura package `src/` + `tests/` | **Machine Learning Classico (Scikit-Learn):** `Pipeline` + `ColumnTransformer` anti-leakage, `SimpleImputer`/`Scaler`/`Encoder`, Regressione, Alberi, Random Forest, Gradient Boosting, K-Means/PCA, `StratifiedKFold` CV, tuning, ROC-AUC/PR-AUC | `antigravity/modulo_03/PROGETTO_MODULO_03.ipynb` |
| **Modulo 4** | **21 Dic – 27 Dic 2026** | Type hinting avanzato (`TypedDict`, `Literal`, `Callable`, `Generic`), gestione `.env`/configurazioni, profiling base e concorrenza `asyncio` | **Deep Learning con PyTorch:** `Tensor`, `autograd`, `Dataset`/`DataLoader`, `nn.Module`, training loop manuale (`zero_grad`/`backward`/`step`, `train()`/`eval()`), CNN, diagnostica BatchNorm/overfitting | `antigravity/modulo_04/PROGETTO_MODULO_04.ipynb` |
| **Modulo 5** | **28 Dic 2026 – 03 Gen 2027** | Clean Architecture per sistemi AI: disaccoppiamento business logic vs modelli, dependency injection leggera, eccezioni custom, test con mock/`monkeypatch` | **Transformer, NLP & Transfer Learning:** Self-Attention Q/K/V, Encoder vs Decoder-only, fine-tuning controllato (freezing selettivo, LR schedule, HF `transformers`, PEFT/LoRA, valutazione oltre TF-IDF) | `antigravity/modulo_05/PROGETTO_MODULO_05.ipynb` |
| **Modulo 6** | **04 Gen – 10 Gen 2027** | Production readiness: zero side-effect a import-time, retry/timeout su I/O esterno, logging strutturato, test suite end-to-end, refactoring critico stile enterprise | **LLM Engineering, RAG & Agenti Affidabili:** Structured Output Pydantic, chunking & RAG eval quantitativa, Tool Calling sicuro, memoria, LangGraph (stato, failure path, HIL `interrupt`) | `antigravity/modulo_06/PROGETTO_MODULO_06.ipynb` |

---

## 3. Dettaglio Operativo per Modulo (Ancorato alla Diagnosi)

### Modulo 1 — Python Core Enterprise, Flusso, Funzioni & NumPy Internals *(27 Nov – 04 Dic)*
- **Lacune reali affrontate:** chiusura definitiva dei bug visti in `esercizio.ipynb`, `esercizi_pratici.ipynb` (39 celle vuote, `eta = print(...)`, `sum` al posto del prodotto), `calcolatrice.py`, `eta_maggiore_o_minore.py` e `analizzatore_di_liste.py`.
- **Contenuti chiave:**
  - `print()` vs `return`, aliasing e mutabilità (`list`/`dict` passati a funzioni, default mutabili).
  - Flusso & edge case (boundary `>=` vs `>`, input vuoti, divisione per zero, `while` di validazione).
  - Collezioni idiomatiche (`list`, `tuple`, `dict`, `set`), slicing, `enumerate`, `zip`, list/dict/set comprehension.
  - Funzioni pure, type hinting base (`int`, `float`, `str`, `bool`, `list[float]`, `float | None`), docstring concise, `try/except` mirati (mai `except:` nudo).
  - NumPy sotto il cofano: buffer contigui in C, `dtype`, `shape`/`strides`, `reshape`/`ravel` vs `flatten` (view vs copy), boolean masking, broadcasting e vettorizzazione al posto dei cicli `for`.
- **Deliverable:** `antigravity/modulo_01/Modulo_01_Python_Core_e_NumPy.ipynb` + `antigravity/modulo_01/PROGETTO_MODULO_01.ipynb`.

### Modulo 2 — OOP Moderna, File/Logging, Testing & Pandas/EDA *(05 Dic – 12 Dic)*
- **Lacune reali affrontate:** passaggio dalla classe giocattolo (`GestorePassword`) a classi progettate bene; correzione delle cattive abitudini di `Pandas/Lezione_7 - Copia.ipynb` (`df['Age'][1]`, `df.mean()` senza `numeric_only`, `to_csv('*.xlsx')`) e del bug di `titanic_exercises.py`.
- **Contenuti chiave:**
  - Classi, `@dataclass`, `@property`, incapsulamento, metodi speciali (`__repr__`, `__eq__`), composizione vs ereditarietà, `ABC`/`Protocol`.
  - I/O robusto (`pathlib.Path`, `with open(..., encoding="utf-8")`, `json`, `csv`), `logging` invece di `print()`, test automatici con `pytest`.
  - Pandas: `loc` vs `iloc`, `.copy()` esplicito, `groupby` + `.agg()`, `merge`/`concat`, gestione `NaN` (`isna`, `fillna`, strategie per colonna), `pd.to_datetime`, visualizzazione diagnostica (`matplotlib`/`seaborn`).
- **Deliverable:** `antigravity/modulo_02/Modulo_02_OOP_Testing_e_Pandas.ipynb` + `antigravity/modulo_02/PROGETTO_MODULO_02.ipynb`.

### Modulo 3 — Python Funzionale/Pydantic & Machine Learning Classico (Scikit-Learn) *(13 Dic – 20 Dic)*
- **Lacune reali affrontate:** colmare il vuoto quasi totale sul ML tabellare e sulla validazione rigorosa (visto finora solo in un piccolo `LogisticRegression` su 200 righe in `esame_sentiment_analysis.ipynb` e nello script incompleto `titanic_exercises.py`).
- **Contenuti chiave:**
  - Generatori (`yield`), iteratori, `*args`/`**kwargs`, decoratori pratici (`@wraps`, timing, retry), modelli `Pydantic` (`BaseModel`, validatori).
  - ML Pipeline senza Data Leakage: `train_test_split(..., stratify=...)`, `ColumnTransformer` + `SimpleImputer` + `StandardScaler`/`OneHotEncoder`, confronto modelli (Linear/Logistic + Ridge/Lasso, Decision Tree, Random Forest, Gradient Boosting/HistGradientBoosting).
  - Cross-validation (`StratifiedKFold`), `GridSearchCV`/`RandomizedSearchCV`, diagnosi bias/varianza, classi sbilanciate (`class_weight`, threshold tuning, ROC-AUC, PR-AUC, F1), clustering (`KMeans`) e `PCA`.
- **Deliverable:** `antigravity/modulo_03/Modulo_03_Python_Avanzato_e_ML.ipynb` + `antigravity/modulo_03/PROGETTO_MODULO_03.ipynb`.

### Modulo 4 — Typing Avanzato, Config/Async & Deep Learning con PyTorch *(21 Dic – 27 Dic)*
- **Lacune reali affrontate:** superare la dipendenza da `keras.Sequential().fit()` (visto in `revisione_esame_parte1.ipynb`) passando al pieno controllo con PyTorch e capendo cosa succede dentro layer, gradienti e `BatchNorm`.
- **Contenuti chiave:**
  - `TypedDict`, `Literal`, `Protocol`, gestione segreti/configurazione con `.env`, cenni pratici ad `asyncio` per chiamate concorrenti.
  - PyTorch core: `Tensor` vs `ndarray` (condivisione memoria su CPU), `requires_grad` & `autograd`, `Dataset` e `DataLoader`, `nn.Module`.
  - Training loop completo scritto a mano (`model.train()`, `optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`, `model.eval()`, `torch.no_grad()`), Early Stopping pulito per singolo run (non condiviso tra modelli!), CNN e diagnosi del crollo `BatchNormalization` nel fine-tuning.
- **Deliverable:** `antigravity/modulo_04/Modulo_04_Typing_e_PyTorch.ipynb` + `antigravity/modulo_04/PROGETTO_MODULO_04.ipynb`.

### Modulo 5 — Clean Architecture AI & Transformer / Transfer Learning *(28 Dic – 03 Gen)*
- **Lacune reali affrontate:** trasformare la teoria dei Transformer vista nei notebook annotati (`05_Transformer_e_LLM_*.ipynb`) e i limiti dell'esame NLP (`stopwords` che tolgono `"non"`, zero test) in competenza implementativa solida.
- **Contenuti chiave:**
  - Architettura modulare per codice AI: separazione business logic / model adapter / I/O, eccezioni custom di dominio, unit test con `pytest` + `monkeypatch`/mock.
  - Transformer dentro il cofano: Scaled Dot-Product Attention ($Q, K, V$), Multi-Head Attention, Causal Masking, Tokenizzazione subword (BPE/WordPiece), Encoder (BERT-like) vs Decoder-only (GPT/Llama).
  - Transfer Learning & Fine-tuning moderno con HuggingFace: gestione `BatchNorm` / freezing layer per layer, learning rate differenziati, introduzione pratica a LoRA/PEFT e quantizzazione consapevole.
- **Deliverable:** `antigravity/modulo_05/Modulo_05_Architecture_e_Transformer.ipynb` + `antigravity/modulo_05/PROGETTO_MODULO_05.ipynb`.

### Modulo 6 — Production LLM Engineering, RAG & Agenti LangGraph + Refactoring Project Work *(04 Gen – 10 Gen)*
- **Lacune reali affrontate:** trasformare gli esercizi `# TODO` incompiuti del 2° anno (`02_esercizi_chaining_routing.ipynb`, `04_Esercitazione_Orchestrator.ipynb`) e i difetti ingegneristici di `project_work/` (side-effect a import-time, rebuild di Chroma a ogni avvio, `config.py` mancante, zero test) in codice da team AI Lutech.
- **Contenuti chiave:**
  - Prompting strutturato con JSON schema / Pydantic `with_structured_output`, retry con backoff e gestione timeout/fallback deterministici.
  - RAG affidabile: chunking semantico/strutturale, filtri su metadati, persistenza vettoriale senza rebuild distruttivi, metriche di valutazione RAG (Precision@K, Recall@K, Faithfulness/Groundedness).
  - Agenti AI in **LangGraph** costruiti da zero: `StateGraph` tipizzato, reducer, tool deterministici con validazione input e path safety, failure path espliciti, Human-in-the-Loop con `interrupt()` + `Command(resume=...)` + checkpointer, test automatici con LLM mockato.
  - **Code Audit finale di `project_work`:** refactoring dei punti critici e simulazione onboarding/colloquio tecnico pre-Lutech.
- **Deliverable:** `antigravity/modulo_06/Modulo_06_LLM_RAG_e_Agenti_Production.ipynb` + `antigravity/modulo_06/PROGETTO_MODULO_06.ipynb`.

---

## 4. Checkpoint e Readiness Finale (10 Gennaio 2027)

Prima di varcare la porta di Lutech l'11/01/2027 dovrai poter dimostrare su codice tuo, senza copia-incolla:
1. Scrivere script e package Python modulari, tipizzati, con `logging`, gestione errori e test `pytest` verdi.
2. Pulire un dataset sporco reale con NumPy/Pandas e addestrare una `Pipeline` ML senza data leakage.
3. Scrivere e debuggare un training loop PyTorch leggendo loss, metriche e curve di overfitting.
4. Costruire un flusso RAG + Agente LangGraph con structured output, logica di business isolata nel codice e failure path testati.
