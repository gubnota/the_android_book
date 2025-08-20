# Паттерны проектирования (Design Patterns)

Паттерны проектирования — это проверенные временем решения распространённых проблем в разработке. Они делятся на три группы: порождающие, структурные и поведенческие.

## Паттерны: кратко с примерами (все 23)

Вот полный список всех 23 классических паттернов проектирования ("Банды четырёх"), сгруппированный по категориям.

### Порождающие (Creational Patterns)

Эти паттерны отвечают за процесс создания объектов, делая систему более гибкой и независимой от конкретных классов.

1.  **Фабричный метод (Factory Method)**
2.  **Абстрактная фабрика (Abstract Factory)**
3.  **Строитель (Builder)**
4.  **Прототип (Prototype)**
5.  **Одиночка (Singleton)**

---

### Структурные (Structural Patterns)

Эти паттерны объясняют, как из классов и объектов образовывать более крупные структуры, сохраняя их гибкость и эффективность.

6.  **Адаптер (Adapter)**
7.  **Мост (Bridge)**
8.  **Компоновщик (Composite)**
9.  **Декоратор (Decorator)**
10. **Фасад (Facade)**
11. **Приспособленец (Flyweight)**
12. **Заместитель (Proxy)**

---

### Поведенческие (Behavioral Patterns)

Эти паттерны определяют алгоритмы и способы взаимодействия между объектами, а также распределение обязанностей между ними.

13. **Цепочка обязанностей (Chain of Responsibility)**
14. **Команда (Command)**
15. **Интерпретатор (Interpreter)**
16. **Итератор (Iterator)**
17. **Посредник (Mediator)**
18. **Хранитель (Memento)**
19. **Наблюдатель (Observer)**
20. **Состояние (State)**
21. **Стратегия (Strategy)**
22. **Шаблонный метод (Template Method)**
23. **Посетитель (Visitor)**

## Первичное описание каждого типа с примерами

### Порождающие

#### 1) Factory Method

**Задача:** делегировать создание подклассам.
**Когда:** семейство продуктов, общая фабрика.

```kotlin
interface Button { fun render(): String }
class WinButton: Button { override fun render() = "Win" }
class MacButton: Button { override fun render() = "Mac" }
abstract class Dialog { abstract fun create(): Button; fun show() = create().render() }
class WinDialog: Dialog() { override fun create() = WinButton() }
```

#### 2) Abstract Factory

**Задача:** фабрика семейства связанных продуктов.

```kotlin
interface UiFactory { fun button(): Button; fun checkbox(): Checkbox }
class WinFactory: UiFactory { /* ... */ }
class MacFactory: UiFactory { /* ... */ }
fun buildUi(f: UiFactory) { val b = f.button(); val c = f.checkbox() }
```

#### 3) Builder

**Задача:** пошаговая сборка сложного объекта.

```kotlin
data class Mail(val to:String, val subj:String?, val body:String)
class MailBuilder {
    var to=""; var subj:String?=null; var body=""
    fun build() = Mail(to, subj, body)
}
val mail = MailBuilder().apply { to="u@x"; subj="Hi"; body="..." }.build()
```

#### 4) Prototype

**Задача:** копирование объектов, избегая `new`.

```kotlin
data class Shape(var x:Int, var y:Int) : Cloneable { public override fun clone() = copy() }
val s1 = Shape(1,2); val s2 = s1.clone()
```

#### 5) Singleton

**Задача:** единственный глобальный экземпляр.

```kotlin
object AppConfig { var baseUrl="https://api"; fun headers() = mapOf("X" to "1") }
```

### Структурные

#### 6) Adapter

**Задача:** совместить несовместимые интерфейсы.

```kotlin
interface MediaPlayer { fun play(mp3:String) }
class AdvancedPlayer { fun playWav(w:String){} }
class WavAdapter(private val adv: AdvancedPlayer): MediaPlayer {
    override fun play(mp3: String) = adv.playWav(mp3.replace(".mp3",".wav"))
}
```

#### 7) Bridge

**Задача:** отделить абстракцию от реализации.

```kotlin
interface Drawer { fun drawCircle(x:Int,y:Int,r:Int) }
class V1: Drawer { override fun drawCircle(x:Int,y:Int,r:Int){} }
class V2: Drawer { override fun drawCircle(x:Int,y:Int,r:Int){} }
class Circle(private val d: Drawer, val x:Int,val y:Int,val r:Int){ fun draw()=d.drawCircle(x,y,r) }
```

#### 8) Composite

**Задача:** древовидные структуры «часть-целое».

```kotlin
interface Node { fun render(): String }
class Leaf(private val text:String): Node { override fun render()=text }
class Group: Node {
    private val children = mutableListOf<Node>()
    fun add(n:Node) { children += n }
    override fun render() = children.joinToString(" ") { it.render() }
}
```

#### 9) Decorator

**Задача:** динамически добавлять поведение.

```kotlin
interface Notifier { fun send(msg:String) }
class Base: Notifier { override fun send(msg:String)=println(msg) }
open class Decor(private val w:Notifier): Notifier { override fun send(msg:String)=w.send(msg) }
class Email(w:Notifier): Decor(w){ override fun send(msg:String){ super.send(msg); println("email:$msg") } }
```

#### 10) Facade

**Задача:** упростить сложную подсистему.

```kotlin
class VideoCodec{}; class AudioCodec{}
class MediaFacade {
    fun export(file:String){ /* orchestrate VideoCodec+AudioCodec */ }
}
```

#### 11) Flyweight

**Задача:** разделять общий неизменяемый state (экономия памяти).

```kotlin
data class Glyph(val code:Int) // intrinsic
object GlyphFactory {
    private val cache = mutableMapOf<Int,Glyph>()
    fun get(code:Int) = cache.getOrPut(code){ Glyph(code) }
}
```

#### 12) Proxy

**Задача:** подмена/кэш/ленивая загрузка/удалённый доступ.

```kotlin
interface Img { fun draw() }
class RealImg(private val path:String): Img { init { /* heavy load */ }; override fun draw(){} }
class CachedImg(private val path:String): Img {
    private var real: RealImg? = null
    override fun draw() { if(real==null) real=RealImg(path); real!!.draw() }
}
```

### Поведенческие

#### 13) Chain of Responsibility

**Задача:** пропускать запрос по цепочке обработчиков.

```kotlin
abstract class Handler(private val next: Handler?=null){
    fun handle(req:String){ if(!process(req)) next?.handle(req) }
    protected abstract fun process(req:String): Boolean
}
class Auth(next:Handler?): Handler(next){ override fun process(r)= r.startsWith("auth:") }
```

#### 14) Command

**Задача:** инкапсулировать запрос как объект (undo/redo).

```kotlin
interface Command { fun exec(); fun undo() }
class Add(private val list:MutableList<Int>, private val v:Int): Command {
    override fun exec(){ list += v }; override fun undo(){ list.removeLast() }
}
```

#### 15) Iterator

**Задача:** единый интерфейс обхода коллекции.

```kotlin
class Range(private val from:Int, private val to:Int): Iterable<Int> {
    override fun iterator() = object: Iterator<Int> {
        var cur = from
        override fun hasNext() = cur <= to
        override fun next() = cur++
    }
}
```

#### 16) Mediator

**Задача:** централизовать взаимодействия между участниками.

```kotlin
class Chat {
    private val users = mutableListOf<User>()
    fun join(u:User){ users += u }
    fun send(from:User, msg:String){ users.filter{it!=from}.forEach{ it.on(msg) } }
}
class User(val name:String, private val chat:Chat){ fun on(msg:String)=println("$name <$msg>"); fun say(m:String)=chat.send(this,m) }
```

#### 17) Memento

**Задача:** снимок состояния для отката.

```kotlin
data class Memento(val text:String)
class Editor { var text=""; fun save()=Memento(text); fun restore(m:Memento){ text=m.text } }
```

#### 18) Observer

**Задача:** подписчики реагируют на изменения.

```kotlin
class Event {
    private val subs = mutableListOf<(String)->Unit>()
    fun subscribe(s:(String)->Unit){ subs += s }
    fun fire(x:String){ subs.forEach{ it(x) } }
}
```

#### 19) State

**Задача:** поведение зависит от внутреннего состояния.

```kotlin
interface PlayerState { fun play(p:Player); fun pause(p:Player) }
class Playing: PlayerState { override fun play(p:Player){}; override fun pause(p:Player){ p.state = Paused() } }
class Paused: PlayerState { override fun play(p:Player){ p.state = Playing() }; override fun pause(p:Player){} }
class Player(var state:PlayerState = Paused()){ fun play()=state.play(this); fun pause()=state.pause(this) }
```

#### 20) Strategy

**Задача:** взаимозаменяемые алгоритмы.

```kotlin
interface Sorter { fun sort(a:MutableList<Int>) }
class Quick: Sorter { override fun sort(a:MutableList<Int>) { a.sort() } }
class Heap: Sorter { override fun sort(a:MutableList<Int>) { a.sort() /* stub */ } }
class Context(private var s:Sorter){ fun set(ns:Sorter){ s=ns }; fun doSort(a:MutableList<Int>)=s.sort(a) }
```

#### 21) Template Method

**Задача:** общий каркас алгоритма с переопределяемыми шагами.

```kotlin
abstract class DataExporter {
    fun export(){ open(); write(); close() }
    protected abstract fun open(); protected abstract fun write(); protected open fun close() {}
}
```

#### 22) Visitor

**Задача:** отделить алгоритмы от структуры объектов.

```kotlin
interface Expr { fun accept(v: Visitor) }
class Num(val v:Int): Expr { override fun accept(v: Visitor)=v.visitNum(this) }
class Add(val l:Expr,val r:Expr): Expr { override fun accept(v:Visitor)=v.visitAdd(this) }
interface Visitor { fun visitNum(n:Num); fun visitAdd(a:Add) }
class Eval: Visitor {
    var res=0; override fun visitNum(n:Num){ res=n.v }
    override fun visitAdd(a:Add){ a.l.accept(this); val left=res; a.r.accept(this); res = left + res }
}
```

#### 23) Interpreter

**Задача:** интерпретировать язык/грамматику через объектную модель.

```kotlin
interface BoolExpr { fun eval(ctx: Map<String, Boolean>): Boolean }
class Var(val name:String): BoolExpr { override fun eval(ctx:Map<String,Boolean>) = ctx[name] == true }
class And(val a:BoolExpr,val b:BoolExpr): BoolExpr { override fun eval(ctx:Map<String,Boolean>) = a.eval(ctx) && b.eval(ctx) }
```

## Быстрые подсказки по выбору паттерна

- **Создание объектов сложно?** → Builder / Abstract Factory / Factory Method.
- **Добавить поведение «на лету»?** → Decorator (а не наследование).
- **Скрыть сложную подсистему?** → Facade (например, Repository).
- **Кэш/ленивая подмена?** → Proxy.
- **Обрабатывать запросы в цепочке?** → Chain of Responsibility (например, Interceptors).
- **Взаимозаменяемые алгоритмы?** → Strategy (например, LayoutManagers).
- **Состояния объекта меняют поведение?** → State (например, UI State).
- **Снимки/откаты?** → Memento (например, onSaveInstanceState).
- **События и подписчики?** → Observer (например, LiveData/Flow).
- **Древовидные структуры?** → Composite (например, View/ViewGroup).
- **Разделить абстракцию и реализацию?** → Bridge.
- **Сохранить память на одинаковых «внутренних» состояниях?** → Flyweight (например, ViewHolder).

## Второй (углубленный) проход по паттернам

### Порождающие (Creational)

#### 1) Factory Method (Фабричный метод)

**Задача:** делегировать создание подклассам.
**Когда:** семейство продуктов, общая фабрика.

**Суть:** Определяет интерфейс для создания объекта, но оставляет подклассам решение о том, какой класс инстанцировать.

```kotlin
interface Button { fun render(): String }
class WinButton: Button { override fun render() = "Отрисована кнопка в стиле Windows" }
class MacButton: Button { override fun render() = "Отрисована кнопка в стиле macOS" }

// Абстрактный создатель с фабричным методом createButton()
abstract class Dialog {
    abstract fun createButton(): Button
    fun show() = "Диалог показывает: ${createButton().render()}"
}

// Конкретные создатели, которые реализуют фабричный метод
class WinDialog: Dialog() { override fun createButton() = WinButton() }
class MacDialog: Dialog() { override fun createButton() = MacButton() }
```

**Пример из мира Android:** Классический пример — статические методы `newInstance()` во фрагментах. Хотя это не строгая реализация паттерна, идея та же: фрагмент сам знает, как создать свой экземпляр и какие аргументы ему нужны, скрывая эту логику от вызывающего кода.

---

#### 2) Abstract Factory (Абстрактная фабрика)

**Задача:** фабрика семейства связанных продуктов.

**Суть:** Предоставляет интерфейс для создания семейств взаимосвязанных объектов, не специфицируя их конкретные классы.

```kotlin
interface Checkbox { fun paint(): String }
class WinCheckbox: Checkbox { override fun paint() = "Чекбокс в стиле Windows" }
class MacCheckbox: Checkbox { override fun paint() = "Чекбокс в стиле macOS" }

// Абстрактная фабрика
interface UiFactory {
    fun createButton(): Button
    fun createCheckbox(): Checkbox
}

// Конкретные фабрики для каждой ОС
class WinFactory: UiFactory {
    override fun createButton() = WinButton()
    override fun createCheckbox() = WinCheckbox()
}

class MacFactory: UiFactory {
    override fun createButton() = MacButton()
    override fun createCheckbox() = MacCheckbox()
}

fun buildUi(factory: UiFactory) {
    val button = factory.createButton()
    val checkbox = factory.createCheckbox()
    // UI построен с использованием элементов одного стиля
}
```

**Пример из мира Android:** Создание фабрики для `ViewModel` с помощью `ViewModelProvider.Factory`. Разные фабрики могут предоставлять `ViewModel` с разными зависимостями (например, для тестов и для продакшена, где в одном случае `Repository` будет тестовым, а в другом — реальным).

---

#### 3) Builder (Строитель)

**Задача:** пошаговая сборка сложного объекта.

**Суть:** Отделяет конструирование сложного объекта от его представления, так что в результате одного и того же процесса конструирования могут получаться разные представления.

```kotlin
// Объект, который мы конструируем
data class Mail(
    val to: String,
    val subject: String?,
    val body: String?,
    val cc: List<String>
)

// Строитель
class MailBuilder(private val to: String) { // `to` как обязательный параметр
    private var subject: String? = null
    private var body: String? = null
    private var cc: List<String> = emptyList()

    fun subject(subject: String) = apply { this.subject = subject }
    fun body(body: String) = apply { this.body = body }
    fun cc(cc: List<String>) = apply { this.cc = cc }

    fun build() = Mail(to, subject, body, cc)
}

val mail = MailBuilder("user@example.com")
    .subject("Hello")
    .body("This is the body.")
    .build()
```

**Пример из мира Android:** Очень распространённый паттерн. `AlertDialog.Builder`, `NotificationCompat.Builder`, `Retrofit.Builder` — все они используют строителя для конфигурации сложных объектов.

---

#### 4) Prototype (Прототип)

**Задача:** копирование объектов, избегая `new`.

**Суть:** Задаёт виды создаваемых объектов с помощью экземпляра-прототипа и создаёт новые объекты путём копирования этого прототипа.

```kotlin
// В Kotlin для data-классов метод copy() реализует этот паттерн "из коробки"
data class Shape(var x: Int, var y: Int, val color: String)

val original = Shape(10, 20, "red")
// Создание точной копии
val exactCopy = original.copy()
// Создание копии с изменённым свойством
val modifiedCopy = original.copy(y = 30, color = "blue")
```

**Пример из мира Android:** Любой `data class` в Kotlin. Также метод `clone()` у `Intent` позволяет создать его копию для модификации.

---

#### 5) Singleton (Одиночка)

**Задача:** единственный глобальный экземпляр.

**Суть:** Гарантирует, что у класса есть только один экземпляр, и предоставляет глобальную точку доступа к нему.

```kotlin
// В Kotlin это делается с помощью ключевого слова `object`
object AppConfig {
    var baseUrl: String = "https://api.example.com"
    fun getAuthHeaders(): Map<String, String> = mapOf("X-API-KEY" to "SECRET_KEY")
}

// Использование:
// val url = AppConfig.baseUrl
```

**Пример из мира Android:** `object` в Kotlin — самый простой способ реализации. Фреймворки внедрения зависимостей, такие как Dagger или Hilt, часто управляют зависимостями как синглтонами в определённом скоупе (например, `@Singleton` или `@ApplicationScope`).

---

### Структурные (Structural)

#### 6) Adapter (Адаптер)

**Задача:** совместить несовместимые интерфейсы.

**Суть:** Преобразует интерфейс одного класса в интерфейс, ожидаемый клиентом. Позволяет классам работать вместе, хотя их интерфейсы несовместимы.

```kotlin
// Целевой интерфейс
interface MediaPlayer { fun play(fileName: String) }

// Адаптируемый класс с несовместимым интерфейсом
class AdvancedPlayer {
    fun playWav(fileName: String) { println("Playing wav file: $fileName") }
    fun playMp4(fileName: String) { println("Playing mp4 file: $fileName") }
}

// Адаптер
class WavAdapter(private val advancedPlayer: AdvancedPlayer): MediaPlayer {
    override fun play(fileName: String) {
        // Адаптируем вызов
        val wavFileName = fileName.replaceAfterLast(".", "wav")
        advancedPlayer.playWav(wavFileName)
    }
}
```

**Пример из мира Android:** `RecyclerView.Adapter`. Он адаптирует ваш список данных (например, `List<User>`) для отображения в `RecyclerView`, создавая и привязывая `ViewHolder`.

---

#### 7) Bridge (Мост)

**Задача:** отделить абстракцию от реализации.

**Суть:** Позволяет изменять абстракцию и реализацию независимо друг от друга. Полезно, когда есть несколько измерений изменчивости.

```kotlin
// Реализация (например, API для отрисовки)
interface Drawer { fun drawCircle(x: Int, y: Int, radius: Int) }
class OpenGlDrawer: Drawer { override fun drawCircle(x: Int, y: Int, r: Int) { /* ... */ } }
class DirectXDrawer: Drawer { override fun drawCircle(x: Int, y: Int, r: Int) { /* ... */ } }

// Абстракция (фигуры)
abstract class Shape(protected val drawer: Drawer) { abstract fun draw() }

class Circle(private val x: Int, private val y: Int, private val r: Int, drawer: Drawer) : Shape(drawer) {
    override fun draw() = drawer.drawCircle(x, y, r)
}

// val circle = Circle(10, 20, 5, OpenGlDrawer())
// val anotherCircle = Circle(50, 60, 15, DirectXDrawer())
```

**Пример из мира Android:** Можно представить `RemoteViews`, которые отделяют описание UI (абстракция) от его фактического рендеринга в другом процессе (реализация), например, в виджетах или уведомлениях.

---

#### 8) Composite (Компоновщик)

**Задача:** древовидные структуры «часть-целое».

**Суть:** Сгруппировывает объекты в древовидные структуры. Позволяет клиентам единообразно обращаться с отдельными объектами и их композициями.

```kotlin
// Общий интерфейс для всех компонентов
interface UiComponent { fun render(): String }

// Лист - простой компонент
class Leaf(private val text: String): UiComponent {
    override fun render() = text
}

// Контейнер - может содержать другие компоненты (листья или контейнеры)
class Group: UiComponent {
    private val children = mutableListOf<UiComponent>()
    fun add(component: UiComponent) { children.add(component) }
    override fun render() = "(${children.joinToString(" ") { it.render() }})"
}
```

**Пример из мира Android:** Система `View` и `ViewGroup`. `ViewGroup` (как `LinearLayout`) может содержать как простые `View` (листья, например, `TextView`), так и другие `ViewGroup` (узлы), образуя дерево UI.

---

#### 9) Decorator (Декоратор)

**Задача:** динамически добавлять поведение.

**Суть:** Гибкая альтернатива наследованию для расширения функциональности. Оборачивает объект для добавления новых "обязанностей".

```kotlin
interface Notifier { fun send(message: String) }
class BaseNotifier: Notifier { override fun send(msg: String) = println("Отправка: $msg") }

// Абстрактный декоратор
open class NotifierDecorator(private val wrapped: Notifier): Notifier {
    override fun send(msg: String) = wrapped.send(msg)
}

// Конкретный декоратор
class EmailDecorator(wrapped: Notifier): NotifierDecorator(wrapped) {
    override fun send(msg: String) {
        super.send(msg)
        println("-> отправлено по Email: $msg")
    }
}
```

**Пример из мира Android:** Класс `ContextWrapper`, который «оборачивает» другой `Context` и может изменять его поведение. Также можно обернуть `InputStream` в `BufferedInputStream` для добавления буферизации.

---

#### 10) Facade (Фасад)

**Задача:** упростить сложную подсистему.

**Суть:** Предоставляет унифицированный и упрощённый интерфейс к набору интерфейсов в подсистеме.

```kotlin
// Сложная подсистема
class VideoCodec; class AudioMixer; class SubtitleEncoder

// Фасад, скрывающий сложность
class MediaExportFacade {
    fun export(filePath: String, format: String) {
        val video = VideoCodec()
        val audio = AudioMixer()
        // ... сложная оркестрация компонентов
        println("Экспорт $filePath в формат $format завершен.")
    }
}
```

**Пример из мира Android:** Паттерн **Repository**. Репозиторий предоставляет простой интерфейс для получения данных (`getUsers()`), скрывая сложность их получения из разных источников (сеть, база данных, кэш).

---

#### 11) Flyweight (Приспособленец)

**Задача:** разделять общий неизменяемый state (экономия памяти).

**Суть:** Эффективная поддержка множества мелких объектов путём разделения общего состояния между ними.

````kotlin
// Внутреннее, разделяемое состояние (неизменяемое)
data class GlyphStyle(val font: String, val color: Int)

// Фабрика для управления пулом приспособленцев
object GlyphFactory {
    private val cache = mutableMapOf<String, GlyphStyle>()
    fun getStyle(font: String, color: Int) =
        cache.getOrPut("$font:$color") { GlyphStyle(font, color) }
}

// Внешнее состояние (уникальное для каждого объекта)
class Glyph(private val charCode: Int, private val style: GlyphStyle)```

**Пример из мира Android:** Механизм переиспользования `ViewHolder` в `RecyclerView`. Вместо создания нового `View` для каждого элемента, `RecyclerView` переиспользует существующие, меняя только их внешнее состояние (данные, которые в них отображаются).

---

#### 12) Proxy (Заместитель)

**Задача:** подмена/кэш/ленивая загрузка/удалённый доступ.

**Суть:** Предоставляет суррогат или «заглушку» для другого объекта, чтобы контролировать доступ к нему.

```kotlin
interface Image { fun display() }

class RealImage(private val path: String): Image {
    init { println("Загрузка тяжелого изображения с диска: $path") }
    override fun display() { println("Отображение изображения: $path") }
}

class CachedImage(private val path: String): Image {
    private var realImage: RealImage? = null // Ленивая инициализация
    override fun display() {
        if (realImage == null) {
            realImage = RealImage(path)
        }
        realImage!!.display()
    }
}
````

**Пример из мира Android:** Использование `Lazy<T>` в Kotlin для отложенной инициализации. Библиотеки, такие как Retrofit, создают прокси-объекты для ваших API-интерфейсов, которые инкапсулируют логику HTTP-запросов.

---

### Поведенческие (Behavioral)

#### 13) Chain of Responsibility (Цепочка обязанностей)

**Задача:** пропускать запрос по цепочке обработчиков.

**Суть:** Позволяет передавать запрос по цепочке объектов-обработчиков. Каждый обработчик решает, либо обработать запрос, либо передать его следующему в цепочке.

```kotlin
abstract class Handler(private val next: Handler? = null) {
    fun handle(request: String) {
        if (!process(request)) {
            next?.handle(request)
        }
    }
    // Возвращает true, если запрос обработан
    protected abstract fun process(request: String): Boolean
}

class AuthHandler(next: Handler?): Handler(next) {
    override fun process(r: String): Boolean {
        if (r.startsWith("auth:")) {
            println("AuthHandler: обработан запрос аутентификации.")
            return true
        }
        return false
    }
}
```

**Пример из мира Android:** Система `Interceptors` в сетевой библиотеке OkHttp. Каждый interceptor в цепочке может обработать, изменить или передать дальше сетевой запрос.

---

#### 14) Command (Команда)

**Задача:** инкапсулировать запрос как объект (undo/redo).

**Суть:** Превращает запрос в самостоятельный объект, содержащий всю информацию о запросе. Позволяет параметризовать методы с разными запросами, ставить их в очередь, а также поддерживать отмену операций.

```kotlin
interface Command { fun execute(); fun undo() }

class AddCommand(
    private val list: MutableList<Int>,
    private val value: Int
): Command {
    override fun execute() { list.add(value) }
    override fun undo() { list.removeLast() }
}
```

**Пример из мира Android:** Объект `Runnable`, который передаётся в `Handler` или `Executor`. `Runnable` инкапсулирует действие (`run()`), которое будет выполнено позже.

---

#### 15) Iterator (Итератор)

**Задача:** единый интерфейс обхода коллекции.

**Суть:** Предоставляет способ последовательного доступа ко всем элементам составного объекта, не раскрывая его внутреннего представления.

```kotlin
// В Kotlin итераторы встроены в язык для всех коллекций
class Range(private val from: Int, private val to: Int): Iterable<Int> {
    override fun iterator() = object: Iterator<Int> {
        var current = from
        override fun hasNext() = current <= to
        override fun next() = if (hasNext()) current++ else throw NoSuchElementException()
    }
}

// for (i in Range(1, 5)) { println(i) }
```

**Пример из мира Android:** `Cursor` для работы с базами данных, который позволяет перебирать строки результата запроса.

---

#### 16) Mediator (Посредник)

**Задача:** централизовать взаимодействия между участниками.

**Суть:** Определяет объект, который инкапсулирует способ взаимодействия набора объектов. Посредник способствует слабой связности.

```kotlin
class ChatRoom {
    private val users = mutableListOf<User>()
    fun join(user: User) { users.add(user) }
    fun sendMessage(from: User, message: String) {
        users.filter { it != from }.forEach { it.receive(from.name, message) }
    }
}

class User(val name: String, private val chatRoom: ChatRoom) {
    init { chatRoom.join(this) }
    fun receive(from: String, msg: String) = println("[$name] $from: $msg")
    fun say(message: String) = chatRoom.sendMessage(this, message)
}
```

**Пример из мира Android:** `ViewModel` часто выступает в роли посредника между несколькими фрагментами, размещёнными в одной активности. Фрагменты сообщают о событиях в `ViewModel`, а `ViewModel` обновляет состояние, на которое подписаны другие фрагменты.

---

#### 17) Memento (Хранитель)

**Задача:** снимок состояния для отката.

**Суть:** Не нарушая инкапсуляции, зафиксировать и вынести за пределы объекта его внутреннее состояние так, чтобы позднее можно было восстановить его.

```kotlin
// Memento содержит состояние
data class EditorMemento(val text: String)

// Originator создаёт и восстанавливает Memento
class Editor {
    var text: String = ""
    fun save(): EditorMemento = EditorMemento(text)
    fun restore(memento: EditorMemento) { text = memento.text }
}
```

**Пример из мира Android:** Механизм `onSaveInstanceState(Bundle)`. `Activity` (Originator) сохраняет своё состояние в `Bundle` (Memento), а система (Caretaker) хранит этот `Bundle` и передаёт его обратно для восстановления.

---

#### 18) Observer (Наблюдатель)

**Задача:** подписчики реагируют на изменения.

**Суть:** Определяет зависимость «один-ко-многим». При изменении состояния одного объекта все зависящие от него оповещаются и обновляются автоматически.

```kotlin
// Наблюдаемый объект
class EventSource {
    private val observers = mutableListOf<(String) -> Unit>()
    fun subscribe(observer: (String) -> Unit) { observers.add(observer) }
    fun unsubscribe(observer: (String) -> Unit) { observers.remove(observer) }
    fun notify(event: String) { observers.forEach { it(event) } }
}
```

**Пример из мира Android:** `LiveData` и `StateFlow` из Jetpack. UI (наблюдатель) подписывается на изменения данных в `ViewModel` (наблюдаемый объект) и автоматически обновляется.

---

#### 19) State (Состояние)

**Задача:** поведение зависит от внутреннего состояния.

**Суть:** Позволяет объекту изменять своё поведение при изменении его внутреннего состояния. Внешне это выглядит так, как будто объект изменил свой класс.

```kotlin
interface PlayerState { fun play(p: Player); fun pause(p: Player) }
class PlayingState: PlayerState {
    override fun play(p: Player) { /* уже играет */ }
    override fun pause(p: Player) { p.state = PausedState() }
}
class PausedState: PlayerState {
    override fun play(p: Player) { p.state = PlayingState() }
    override fun pause(p: Player) { /* уже на паузе */ }
}
class Player(var state: PlayerState = PausedState()) {
    fun play() = state.play(this)
    fun pause() = state.pause(this)
}
```

**Пример из мира Android:** Управление состоянием экрана (UI State) в MVVM/MVI. Экран может находиться в состояниях `Loading`, `Content`, `Error`. В зависимости от текущего состояния UI отображает разные компоненты.

---

#### 20) Strategy (Стратегия)

**Задача:** взаимозаменяемые алгоритмы.

**Суть:** Определяет семейство алгоритмов, инкапсулирует каждый из них и делает их взаимозаменяемыми.

```kotlin
interface Sorter { fun sort(list: MutableList<Int>) }
class QuickSort: Sorter { override fun sort(list: MutableList<Int>) = list.sort() }
class BubbleSort: Sorter { override fun sort(list: MutableList<Int>) { /* ... */ } }

class SortContext(private var sorter: Sorter) {
    fun setStrategy(newSorter: Sorter) { this.sorter = newSorter }
    fun executeSort(list: MutableList<Int>) = sorter.sort(list)
}
```

**Пример из мира Android:** Использование разных `LayoutManager` (`LinearLayoutManager`, `GridLayoutManager`) для одного и того же `RecyclerView`. `RecyclerView` (контекст) делегирует алгоритм расположения элементов выбранной `LayoutManager` (стратегии).

---

#### 21) Template Method (Шаблонный метод)

**Задача:** общий каркас алгоритма с переопределяемыми шагами.

**Суть:** Определяет «скелет» алгоритма, оставляя определение некоторых шагов субклассам.

```kotlin
abstract class DataExporter {
    // Шаблонный метод
    fun export() {
        connect()
        writeData()
        close()
    }
    protected abstract fun connect()
    protected abstract fun writeData()
    protected open fun close() { println("Соединение закрыто.") }
}
```

**Пример из мира Android:** Абстрактные классы-адаптеры, например, `RecyclerView.Adapter`, где `onCreateViewHolder` и `onBindViewHolder` являются абстрактными шагами в общем алгоритме отображения списка.

---

#### 22) Visitor (Посетитель)

**Задача:** отделить алгоритмы от структуры объектов.

**Суть:** Представляет операцию, которая будет выполняться над элементами структуры объектов. Позволяет определить новую операцию, не изменяя классы этих элементов.

```kotlin
interface Expr { fun accept(visitor: Visitor) }
class Num(val value: Int): Expr { override fun accept(v: Visitor) = v.visitNum(this) }
class Add(val left: Expr, val right: Expr): Expr { override fun accept(v: Visitor) = v.visitAdd(this) }

interface Visitor { fun visitNum(n: Num); fun visitAdd(a: Add) }
class EvalVisitor: Visitor {
    var result = 0
    override fun visitNum(n: Num) { result = n.value }
    override fun visitAdd(a: Add) {
        a.left.accept(this); val leftResult = result
        a.right.accept(this); val rightResult = result
        result = leftResult + rightResult
    }
}
```

**Пример из мира Android:** Не очень распространён, но может использоваться в инструментах обработки кода, таких как `lint`, где «посетитель» обходит дерево абстрактного синтаксиса кода.

---

#### 23) Interpreter (Интерпретатор)

**Задача:** интерпретировать язык/грамматику через объектную модель.

**Суть:** Для заданного языка определяет представление его грамматики, а также интерпретатор этой грамматики.

```kotlin
interface BoolExpr { fun eval(ctx: Map<String, Boolean>): Boolean }
class VarExpr(val name: String): BoolExpr { override fun eval(ctx: Map<String, Boolean>) = ctx[name] == true }
class AndExpr(val left: BoolExpr, val right: BoolExpr): BoolExpr {
    override fun eval(ctx: Map<String, Boolean>) = left.eval(ctx) && right.eval(ctx)
}
```

**Пример из мира Android:** Парсинг регулярных выражений или обработка сложных форматов deep-link.
