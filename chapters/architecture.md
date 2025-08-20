# Архитектурные стили: MVP / MVVM / MVI

Архитектурные паттерны презентационного слоя определяют, как организовать взаимодействие между UI, логикой отображения и данными. Важно понимать, что это не архитектура всего приложения, а именно **архитектура слоя представления (Presentation Layer)**. Они не диктуют, как организовывать бизнес-логику или слой данных — это остаётся на усмотрение разработчика.

Все современные паттерны (MVP, MVVM, MVI) являются эволюцией классического паттерна **MVC**.

### Прародитель: MVC (Model-View-Controller)

Созданный в конце 70-х, MVC был призван отделить данные и бизнес-правила (Model) от их визуального представления (View) и логики обработки пользовательского ввода (Controller).

- **Model:** Содержит данные и бизнес-логику. Ничего не знает о View и Controller.
- **View:** Отвечает за UI. Наблюдает за изменениями напрямую в **Model** и отображает их. Сообщает **Controller** о действиях пользователя.
- **Controller:** Получает ввод от View и обновляет **Model**. Не передаёт данные в View.

Ключевой момент: View и Controller тесно связаны, и View имеет прямую зависимость от Model. Это создавало проблемы с тестируемостью и приводило к смешиванию ответственностей.

---

### MVP (Model–View–Presenter)

MVP возник как ответ на проблемы MVC, с целью повысить тестируемость и лучше разделить обязанности.

- **Идея:** `View` (UI) становится максимально пассивным («скромным объектом»), а вся логика выносится в `Presenter`. В отличие от MVC, **View больше не зависит от Model**.
- **Связи:** View ↔ Presenter (двунаправленная связь через интерфейс), Presenter ↔ Model. Presenter выступает посредником: получает данные из Model и передает их в View для отображения.
- **Плюсы:**
  - **Высокая тестируемость:** Presenter зависит от `View` через интерфейс, что позволяет легко подменять реальную View на mock-объект в тестах.
  - **Тонкий UI:** Вся логика находится в Presenter, а View (Activity/Fragment) занимается только отображением.
- **Минусы:**
  - **«Божественный» Presenter:** Presenter может разрастаться и брать на себя слишком много обязанностей.
  - **Ручное управление жизненным циклом:** Presenter должен вручную подключаться и отключаться от View (`attach`/`detach`), что является частым источником утечек памяти при смене конфигурации.
- **Когда:** Актуален для поддержки унаследованных экранов на базе Android Views или когда требуется строгая изоляция логики от платформы через интерфейсы.

**Compose-набросок (MVP):**

```kotlin
// Контракт, который должны реализовать View и Presenter
interface LoginContract {
    interface View {
        fun showLoading(show: Boolean)
        fun showError(msg: String)
        fun navigateHome()
    }
    interface Presenter {
        fun attach(view: View)
        fun detach()
        fun onLogin(email: String, pass: String)
    }
}

class LoginPresenter(private val repo: AuthRepo) : LoginContract.Presenter {
    private var view: LoginContract.View? = null // Ссылка на View через интерфейс

    override fun attach(v: LoginContract.View) { view = v }
    override fun detach() { view = null } // Крайне важно для предотвращения утечек

    override fun onLogin(email: String, pass: String) {
        view?.showLoading(true)
        repo.login(email, pass)
            .onSuccess { view?.navigateHome() }
            .onFailure { view?.showError(it.message ?: "Error") }
        view?.showLoading(false)
    }
}

@Composable
fun LoginScreenMVP(presenter: LoginContract.Presenter) {
    var loading by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }

    // Анонимная реализация интерфейса View
    val view = remember {
        object : LoginContract.View {
            override fun showLoading(show: Boolean) { loading = show }
            override fun showError(msg: String) { error = msg }
            override fun navigateHome() { /* navController.navigate("home") */ }
        }
    }
    // Привязка Presenter к жизненному циклу Composable
    DisposableEffect(presenter) {
        presenter.attach(view)
        onDispose { presenter.detach() }
    }
    // UI...
}
```

---

### MVVM (Model–View–ViewModel)

MVVM был представлен Microsoft как способ упростить разработку UI, особенно с декларативными фреймворками.

- **Идея:** `ViewModel` является **моделью для View**. Она подготавливает и хранит состояние UI, на которое View подписывается и реагирует. Ключевое отличие от MVP: **ViewModel не имеет ссылки на View**.
- **Связи:** View → ViewModel (вызывает методы для обработки событий), ViewModel → View (через наблюдаемые потоки данных, такие как `StateFlow` или `LiveData`). Поток данных однонаправленный.
- **Плюсы:**
  - **Устойчивость к смене конфигурации:** `androidx.lifecycle.ViewModel` переживает пересоздание Activity/Fragment.
  - **Отсутствие утечек памяти:** Так как ViewModel не знает о View, нет риска утечки `Context`.
  - **Простота тестирования:** ViewModel можно тестировать как обычный класс, без mock-объектов для View.
  - Идеально сочетается с декларативным подходом Jetpack Compose.
- **Минусы:**
  - Бизнес-логика может «протечь» во ViewModel, если не выделить её в отдельные классы (например, UseCase/Interactor).
  - Состояние UI может стать слишком большим и сложным для управления.
- **Когда:** Стандартный и рекомендуемый Google паттерн для современной Android-разработки.

> **Важное замечание:** Класс `androidx.lifecycle.ViewModel` — это лишь вспомогательный инструмент, который помогает реализовать паттерн MVVM, сохраняя объект при смене конфигурации. Сам паттерн — это идея об однонаправленном потоке данных и отсутствии у ViewModel ссылки на View.

**Compose-пример (MVVM):**

```kotlin
// Объект, описывающий полное состояние экрана
data class LoginUiState(
    val email: String = "",
    val pass: String = "",
    val loading: Boolean = false,
    val error: String? = null
)

class LoginViewModel(private val repo: AuthRepo) : ViewModel() {
    private val _uiState = MutableStateFlow(LoginUiState())
    val uiState: StateFlow<LoginUiState> = _uiState.asStateFlow()

    fun onEmailChanged(e: String) {
        _uiState.update { it.copy(email = e) }
    }

    fun onPassChanged(p: String) {
        _uiState.update { it.copy(pass = p) }
    }

    fun onLoginClicked() = viewModelScope.launch {
        _uiState.update { it.copy(loading = true, error = null) }
        runCatching { repo.login(_uiState.value.email, _uiState.value.pass) }
            .onSuccess { /* navigate */ }
            .onFailure { e -> _uiState.update { it.copy(error = e.message) } }
        _uiState.update { it.copy(loading = false) }
    }
}

@Composable
fun LoginScreenMVVM(vm: LoginViewModel = viewModel()) {
    val state by vm.uiState.collectAsState()
    // UI полностью управляется объектом `state`
    // TextField(value = state.email, onValueChange = vm::onEmailChanged) ...
    // Button(onClick = vm::onLoginClicked, enabled = !state.loading) ...
}
```

---

### MVI (Model–View–Intent)

MVI — это эволюция MVVM, делающая поток данных ещё более строгим и предсказуемым.

- **Идея:** Весь поток данных строится вокруг цикла:
  1.  **View** отправляет **Intent** (намерение/действие пользователя).
  2.  **ViewModel/Store** обрабатывает Intent, изменяет состояние и генерирует новое **State**.
  3.  **View** получает новое **State** и просто отображает его.
- **Ключевые принципы:**
  1.  **Единый источник состояния (Single Source of State):** ViewModel предоставляет один наблюдаемый объект `State`, который представляет всё состояние UI. Это гарантирует консистентность.
  2.  **Однонаправленный поток данных (Unidirectional Data Flow):** Состояние течёт только в одном направлении (от ViewModel к View). Изменения инициируются только через Intents.
- **Связи:** View → Intents → ViewModel → State → View.
- **Плюсы:**
  - **Предсказуемость:** Состояние меняется только в одном месте в ответ на конкретные действия. Это упрощает отладку и логирование.
  - **Тестируемость:** Легко тестировать "редьюсеры" (функции, которые превращают (Intent + Old State) в New State).
- **Минусы:**
  - **Многословность:** Требует создания дополнительных классов/объектов для `Intents` и `State`.
  - Требует продуманного подхода к обработке сайд-эффектов (например, сетевых запросов).
- **Когда:** На сложных экранах с множеством состояний, событий и асинхронных операций, где управление состоянием становится сложной задачей.

**Compose-пример (MVI):**

```kotlin
// Намерения, которые может совершить пользователь
sealed interface LoginIntent {
    data class EmailChanged(val value: String) : LoginIntent
    data class PassChanged(val value: String) : LoginIntent
    data object Submit : LoginIntent
}

// Состояние экрана
data class LoginState(
    val email: String = "", val pass: String = "",
    val loading: Boolean = false, val error: String? = null
)

class LoginViewModel(private val repo: AuthRepo) : ViewModel() {
    private val _state = MutableStateFlow(LoginState())
    val state: StateFlow<LoginState> = _state

    // Единственная точка входа для всех действий пользователя
    fun dispatch(intent: LoginIntent) {
        when (intent) {
            is LoginIntent.EmailChanged -> _state.update { it.copy(email = intent.value) }
            is LoginIntent.PassChanged  -> _state.update { it.copy(pass = intent.value) }
            LoginIntent.Submit -> submit()
        }
    }

    private fun submit() = viewModelScope.launch {
        _state.update { it.copy(loading = true, error = null) }
        runCatching { repo.login(_state.value.email, _state.value.pass) }
            .onSuccess { /* navigate */ }
            .onFailure { e -> _state.update { it.copy(error = e.message) } }
        _state.update { it.copy(loading = false) }
    }
}

@Composable
fun LoginScreenMVI(vm: LoginViewModel = viewModel()) {
    val state by vm.state.collectAsState()
    // UI отправляет намерения (Intents) вместо прямого вызова методов
    // TextField(value = state.email, onValueChange = { vm.dispatch(LoginIntent.EmailChanged(it)) })
    // Button(onClick = { vm.dispatch(LoginIntent.Submit) }, enabled = !state.loading)
}
```

---

**Выбор стиля:**

- **MVVM** — золотой стандарт и отличный выбор по умолчанию для большинства экранов. Он обеспечивает хороший баланс между структурой и простотой.
- **MVI** — мощный инструмент для сложных экранов, где предсказуемость состояния критически важна.
- **MVP** — в основном для поддержки легаси-кода на Android Views или для проектов, где требуется максимальная отвязка от Android-фреймворка через интерфейсы.
