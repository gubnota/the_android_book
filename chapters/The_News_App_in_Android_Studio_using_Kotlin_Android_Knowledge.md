# The News App in Android Studio using Kotlin ｜ Android Knowledge

This chapter introduces a comprehensive series on building a news application using Android Studio and Kotlin. This project is designed to cover several advanced Android development topics, making it an excellent resource for those looking to deepen their understanding of modern Android architecture and best practices.

## Project Overview

The News App project is structured as a series of lessons, due to its size and complexity. It delves into five major advanced topics, integrating them into a single functional application:

1.  **MVVM (Model-View-ViewModel):** A robust architectural pattern for building maintainable and testable UIs.
2.  **Retrofit:** A type-safe HTTP client for Android and Java, used for making API calls.
3.  **Navigation Component:** A framework for navigating between destinations in your app, simplifying single-activity application design.
4.  **Coroutines:** Kotlin's feature for asynchronous programming, enabling cleaner and more efficient background operations.
5.  **Room Database:** An abstraction layer over SQLite, making it easier to work with local persistence.

It's highly recommended to review these topics before diving deep into the project.

### Application Demo

The news app is designed to be minimal yet fully functional, featuring:

*   **Bottom Navigation:** With three primary categories:
    *   **Headlines:** Displays the latest news fetched in real-time from a news API.
    *   **Favorites:** Allows users to save articles for later viewing.
    *   **Search:** Enables users to search for specific news articles.
*   **Article Viewing:** Clicking on a news article opens it within a web view inside the app.
*   **Saving Favorites:** Articles can be saved to the favorite section using a Floating Action Button (FAB).
*   **Managing Favorites:** Saved articles are displayed in the favorites section and can be removed by swiping, with an undo option available.
*   **Real-time Search:** The search functionality provides real-time results based on user input.

While the app's functionality might appear straightforward, it involves a significant amount of underlying code to achieve its features.

### Technical Foundation

The core technical components enabling this application include:

*   **News API:** Utilized to fetch real-time news data.
*   **RecyclerView:** For efficiently displaying lists of news articles.
*   **WebView:** To render full articles within the application.
*   **Room Database:** For local persistence of favorite articles, ensuring they remain available even after closing the app.
*   **MVVM:** To organize the project structure into distinct Model, View, and ViewModel layers, enhancing maintainability.
*   **Navigation Component:** To manage seamless transitions between different screens (fragments) in the app.

---

## Project Setup and Initial Configuration

This initial phase focuses on setting up the Android Studio project, configuring dependencies, and designing the basic user interface using XML layouts and the Navigation Component.

### Setting Up Android Studio Project

1.  **Create New Project:** Open Android Studio, select "Empty Views Activity," and name the activity "The News App."
2.  **Define Colors (`colors.xml`):**
    *   Add `purple` with hex code `#593C8F`.
    *   Add `yellow` with hex code `#FFC000`.
3.  **Configure Themes (`themes.xml`):**
    *   Uncomment and set `colorPrimary` to `@color/purple`.
    *   Duplicate and set `colorPrimaryVariant` to `@color/purple`.
    *   Set `android:statusBarColor` to `@color/purple`.
4.  **Custom Active Indicator for Bottom Navigation:**
    *   By default, the active indicator for bottom navigation items is white. To change it to `yellow`, create a custom theme.
    *   Define a new style named `App.Custom.Indicator` with `parent="Widget.Material3.BottomNavigationView.ActiveIndicator"` and set `android:color` to `@color/yellow`.
5.  **Add Drawables (Icons and Borders):**
    *   **Icons:** Add three vector assets to the `drawable` folder for the bottom navigation:
        *   `language` (for Headlines)
        *   `favorites`
        *   `search`
    *   **Search Border:** Create a new drawable resource file named `search_border.xml`. Define a stroke with `@color/purple` and `2dp` width, and set corner radius to `14dp`.
6.  **Permissions (`AndroidManifest.xml`):**
    *   Request necessary permissions for network access:
        *   `<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />`
        *   `<uses-permission android:name="android.permission.INTERNET" />`

### Dependencies and Plugins

Dependencies are crucial for incorporating external libraries and functionalities.

1.  **`build.gradle (Project)`:**
    *   Add `classpath` for Navigation Component.
    *   Add `id 'com.google.devtools.ksp'` plugin.
        *   **KSP (Kotlin Symbol Processing):** KSP is a powerful and faster alternative to KAPT (Kotlin Annotation Processing Tool) for analyzing and processing Kotlin code. The official documentation recommends migrating to KSP for better performance.
2.  **`build.gradle (Module)`:**
    *   Apply `ksp` and `navigation-safe-args` plugins.
    *   Set `compileSdk` to `34` and `targetSdk` to `34`.
    *   Enable `viewBinding` in `buildFeatures`.
    *   Add dependencies for:
        *   **ViewModel:** For MVVM architecture.
        *   **Room Database:** For local data persistence.
        *   **Coroutines:** For asynchronous programming.
        *   **Retrofit:** For network requests to the News API.
        *   **Navigation Component:** For app navigation.
        *   **Glide:** For efficient image loading and caching from URLs.
    *   **Note:** If you face issues after syncing, ensure your Gradle and Kotlin versions are compatible.

### UI Structure and Layouts

1.  **Package Structure:**
    *   Organize your project into logical packages to enhance readability and maintainability:
        *   `adapters`: For `RecyclerView` adapters.
        *   `api`: For Retrofit-related classes.
        *   `db`: For Room Database-related classes.
        *   `models`: For data classes (e.g., JSON response models).
        *   `repository`: For data handling logic.
        *   `util`: For utility classes (e.g., constants, resource management).
        *   `ui`: For UI-related classes (e.g., `NewsActivity`, ViewModels, fragments).
    *   Rename `MainActivity.kt` to `NewsActivity.kt` using the refactor tool (`Shift + F6`) to ensure all references are updated. Move it to the `ui` package.
    *   Create a `fragments` sub-package inside `ui` for all fragments:
        *   `ArticleFragment`
        *   `FavoriteFragment`
        *   `SearchFragment`
        *   `HeadlinesFragment`
2.  **Bottom Navigation Menu (`bottom_navigation_menu.xml`):**
    *   Create a new `menu` directory and a `menu resource file` named `bottom_navigation_menu.xml`.
    *   Define three `item` elements corresponding to the fragments:
        *   `id: @id/headlinesFragment`, `title: "Headlines"`, `icon: @drawable/ic_language`.
        *   `id: @id/favoriteFragment`, `title: "Favorites"`, `icon: @drawable/ic_favorite`.
        *   `id: @id/searchFragment`, `title: "Search"`, `icon: @drawable/ic_search`.
3.  **XML Layout Designs:**
    *   **`fragment_article.xml`:** Uses a `WebView` to display article content seamlessly within the app, and includes a `FloatingActionButton` (FAB) to save the article to favorites.
    *   **`fragment_favorites.xml`:** Contains a `TextView` for the title and a `RecyclerView` to display saved favorite articles.
    *   **`item_error.xml`:** A simple layout to display "No internet" message with a "Retry" `Button`.
    *   **`fragment_headlines.xml`:** Includes a `TextView` for the headlines title, a `RecyclerView` for articles, an `<include>` tag for `item_error.xml`, and a `ProgressBar` for pagination loading states.
    *   **`fragment_search.xml`:** Contains a `TextView` for the search title, an `EditText` for the search bar (with `search_border` background), a `RecyclerView` for search results, and also includes `item_error.xml` and a `ProgressBar`.
    *   **`item_news.xml`:** (For individual items in RecyclerView) Features an `ImageView` for the article image, `TextView`s for news source, article title, article description (2 lines max), and publication date/time.
    *   **`activity_news.xml`:** Contains a `FrameLayout` with a `FragmentContainerView` (named `nav_host_fragment`) and a `BottomNavigationView` where the `bottom_navigation_menu.xml` is attached, and the custom active indicator style is applied.

### Navigation Graph

1.  **`news_nav_graph.xml`:**
    *   Create a new `navigation` directory and a `navigation resource file` named `news_nav_graph.xml`.
    *   Define a `nav_host` and add destinations for all four fragments: `headlinesFragment`, `favoriteFragment`, `searchFragment`, and `articleFragment`.
    *   **Navigation Flow:** All three primary fragments (`headlines`, `favorite`, `search`) will navigate to the `articleFragment` when an article is selected.
    *   Set `headlinesFragment` as the `startDestination`.
    *   **Arguments:** In `articleFragment`, add an `argument` tag (e.g., `name="article"`, `argType="com.yourpackage.models.Article"`). This allows passing article data safely between fragments.

### Obtaining News API Key

1.  **NewsAPI.org:** Visit NewsAPI.org. This widely used API offers a free tier, is easy to integrate, and provides extensive customization options (country, language, publishers, timing).
2.  **Get API Key:** Sign up as a new user, fill in the details, and select "I'm an individual." Upon submission, you will receive your unique API key.
3.  **Security:** Keep your API key private and secure. It will also be sent to your registered email.

---

## Data Layer: Network Integration (Retrofit)

This section focuses on connecting the News API with the application using Retrofit and converting the received JSON data into Kotlin data classes.

### Understanding News API and JSON Data

1.  **News API Documentation:**
    *   Log in to NewsAPI.org and navigate to the documentation.
    *   Select the "Top Headlines" endpoint, which provides live, top, and breaking headlines.
    *   The API returns data in **JSON (JavaScript Object Notation)** format.
        *   **JSON Structure:**
            *   `[` (Square brackets) denotes an array.
            *   `{` (Curly braces) denotes an object.
            *   Key-value pairs are separated by a colon (`:`).
            *   Objects within an array are separated by a comma (`,`).
    *   **Response Objects:** Key objects in the API response include: `status`, `totalResults`, and `articles` (an array of individual news articles).
        *   **Inside `articles`:** Each article contains `source` (an object with `id` and `name`), `author`, `title`, `description`, `url`, `urlToImage` (image URL), `publishedAt`, and `content`.
    *   **Request Parameters:** Customization options include: `apiKey` (mandatory), `country`, `category`, `q` (keyword for search), `pageSize`, and `page`.

### Converting JSON to Kotlin Data Classes

JSON data needs to be converted into Kotlin data classes for the app's compiler to understand and work with it.

1.  **JSON to Kotlin Class Plugin:**
    *   In Android Studio, go to `File -> Settings -> Plugins`.
    *   Install the "JSON to Kotlin Class" plugin. This plugin automates the creation of data classes from JSON.
2.  **Generate Data Classes:**
    *   Copy raw JSON data from the News API "Top Headlines" URL.
    *   In Android Studio, right-click on the `models` package -> `New -> Kotlin class from JSON`.
    *   Paste the JSON data and click "Format."
    *   The plugin will automatically generate three data classes: `NewsResponse` (containing `articles`, `status`, `totalResults`), `Article` (containing properties like `author`, `content`, `description`, etc.), and `Source` (containing `id` and `name`).
    *   Name the root class `NewsResponse`.
    *   **Important:** Change the `articles` list in `NewsResponse` to `MutableList` for flexibility.

### Defining Constants

Create a `Constants` class in the `util` package to store values that won't change throughout the application.

1.  **`Constants.kt`:**
    *   Use a `companion object` to define static constant values:
        *   `API_KEY = "YOUR_NEWS_API_KEY"` (replace with your actual key).
        *   `BASE_URL = "https://newsapi.org/"` (the base URL of the API).
        *   `SEARCH_NEWS_TIME_DELAY = 500L` (a delay for search operations to prevent excessive API calls).
        *   `QUERY_PAGE_SIZE = 20` (number of articles per page for pagination).

### News API Interface (`NewsAPI.kt`)

Create an interface in the `api` package that defines the API endpoints using Retrofit annotations.

1.  **`NewsAPI.kt`:**
    *   This is a plain interface for Retrofit.
    *   **`getHeadlines()` function:**
        *   `@GET("v2/top-headlines")`: Specifies the endpoint.
        *   `suspend fun getHeadlines(@Query("country") countryCode: String = "us", @Query("page") pageNumber: Int = 1, @Query("apiKey") apiKey: String = API_KEY): Response<NewsResponse>`: Defines query parameters and return type. It's a suspend function for coroutines.
    *   **`searchNews()` function:**
        *   `@GET("v2/everything")`: Endpoint for searching all news.
        *   `suspend fun searchNews(@Query("q") searchQuery: String, @Query("page") pageNumber: Int = 1, @Query("apiKey") apiKey: String = API_KEY): Response<NewsResponse>`: Defines query parameters and return type.

### Retrofit Instance (`RetrofitInstance.kt`)

Set up a singleton Retrofit instance to manage API calls.

1.  **`RetrofitInstance.kt`:**
    *   Use a `companion object` to create a singleton instance using `by lazy` initialization.
    *   Configure an `HttpLoggingInterceptor` for debugging.
    *   Create an `OkHttpClient` with the `logging` interceptor.
    *   Build the `Retrofit` instance using `Retrofit.Builder()`: `baseUrl(BASE_URL)`, `addConverterFactory(GsonConverterFactory.create())`, `client(client)`.
    *   Create an implementation of the `NewsAPI` interface: `retrofit.create(NewsAPI::class.java)`.

---

## Data Layer: Local Persistence (Room Database)

This section focuses on integrating Room Database to persist favorite news articles locally within the app.

### Why Room Database?

The Room database is essential for storing favorite news articles. This ensures that even if the user closes and reopens the app, their saved articles remain accessible in the favorites tab.

### Room Database Components

Room Database simplifies SQLite interactions by providing an abstraction layer. It consists of three main components:

1.  **Entity:** Defines the structure of a database table.
2.  **DAO (Data Access Object):** Provides methods for performing database operations (CRUD: Create, Read, Update, Delete).
3.  **Database:** Serves as the main access point to the underlying SQLite database.

### 1. Entity: `Article.kt`

Modify the `Article` data class (from `models` package) to serve as a Room entity.

1.  **`Article.kt`:**
    *   Add `@Entity(tableName = "articles")` annotation above the `data class Article(...)` declaration.
    *   Add a primary key: `id: Int? = null`. Annotate `id` with `@PrimaryKey(autoGenerate = true)`.
    *   Make the `Article` class `Serializable`: `data class Article(...) : Serializable`. This is necessary for passing `Article` objects between fragments via arguments.

### 2. DAO: `ArticleDAO.kt`

Create an interface in the `db` package that defines the methods for interacting with the `articles` table.

1.  **`ArticleDAO.kt`:**
    *   Create a new interface named `ArticleDAO`.
    *   Annotate the interface with `@Dao`.
    *   **`upsert()` function:**
        *   `@Insert(onConflict = OnConflictStrategy.REPLACE)`: Annotates for inserting/updating data, replacing conflicts.
        *   `suspend fun upsert(article: Article): Long`: Suspend function returning the `id` of the inserted/updated row.
    *   **`getAllArticles()` function:**
        *   `@Query("SELECT * FROM articles")`: SQL query to select all articles.
        *   `fun getAllArticles(): LiveData<List<Article>>`: Returns `LiveData` for real-time UI updates.
    *   **`deleteArticle()` function:**
        *   `@Delete`: Annotates for deleting data.
        *   `suspend fun deleteArticle(article: Article)`: Suspend function to delete an article.

### Type Converters: `Converters.kt`

Room database only supports primitive data types directly. Complex objects like `Source` (nested inside `Article`) need to be converted.

1.  **`Converters.kt`:**
    *   Create a new class named `Converters` in the `db` package.
    *   Annotate the class with `@TypeConverter`.
    *   **`fromSource()` function:** `@TypeConverter fun fromSource(source: Source): String`: Converts a `Source` object into a `String` (source `name`).
    *   **`toSource()` function:** `@TypeConverter fun toSource(name: String): Source`: Converts a `String` (source name) back into a `Source` object.

### 3. Database: `ArticleDatabase.kt`

Create an abstract class that represents the Room database.

1.  **`ArticleDatabase.kt`:**
    *   Create a new abstract class named `ArticleDatabase` in the `db` package.
    *   Annotate the class with `@Database(entities = [Article::class], version = 1)` and `@TypeConverters(Converters::class)`.
    *   Extend `RoomDatabase`.
    *   Declare an abstract function to access the DAO: `abstract fun getArticleDao(): ArticleDAO`.
    *   **Companion Object (Singleton Pattern):**
        *   Implement the singleton pattern using a `companion object`, `@Volatile` instance, and `synchronized` block to ensure only one database instance.
        *   The `invoke` operator function provides a convenient way to get the database instance: `ArticleDatabase(context)`.
        *   The `createDatabase` function uses `Room.databaseBuilder(...)` to build the database instance.

---

## Data Management and UI Presentation

This section focuses on creating the `NewsRepository` for managing data sources and the `NewsAdapter` for displaying news articles in `RecyclerViews`, along with a utility class for handling resource states.

### News Repository (`NewsRepository.kt`)

The `NewsRepository` acts as a centralized data source, abstracting whether data comes from the local Room database or the remote Retrofit API.

1.  **`NewsRepository.kt`:**
    *   Create a new class named `NewsRepository` in the `repository` package.
    *   Its constructor takes `private val db: ArticleDatabase`. It implicitly uses `RetrofitInstance.api`.
    *   **Network Functions:** `suspend fun getHeadlines(...)` and `suspend fun searchNews(...)` call `RetrofitInstance.api`.
    *   **Database Functions:** `suspend fun upsert(...)`, `fun getFavoriteNews()`, and `suspend fun deleteArticle(...)` call `db.getArticleDao()`.

### News Adapter (`NewsAdapter.kt`)

The `NewsAdapter` is responsible for binding news article data to the `RecyclerView` items.

1.  **`NewsAdapter.kt`:**
    *   Create a new class named `NewsAdapter` in the `adapters` package, extending `RecyclerView.Adapter<NewsAdapter.ArticleViewHolder>`.
    *   **`ArticleViewHolder` (Inner Class):** An `inner class` that extends `RecyclerView.ViewHolder` and holds references to UI components from `item_news.xml`.
    *   **`onCreateViewHolder()`:** Inflates `item_news.xml`.
    *   **`DiffUtil.ItemCallback` and `AsyncListDiffer`:** Used for efficient `RecyclerView` updates. Define a `DiffUtil.ItemCallback<Article>` to compare items and initialize `AsyncListDiffer`.
    *   **`getItemCount()`:** Returns `differ.currentList.size`.
    *   **`onBindViewHolder()`:** Binds `Article` data to `ArticleViewHolder` components. Uses **Glide** for image loading.
    *   **`onItemClickListener`:** A nullable function type `((Article) -> Unit)?` to handle item click events, set via `fun setOnItemClickListener(listener: (Article) -> Unit)`.

### Resource Sealed Class (`Resource.kt`)

The `Resource` sealed class is a common pattern in Android to represent different states of a network or database operation (loading, success, error).

1.  **`Resource.kt`:**
    *   Create a new `sealed class` named `Resource` in the `util` package:
        *   `sealed class Resource<T>(val data: T? = null, val message: String? = null)`
    *   Define three inner classes that extend `Resource`:
        *   `class Success<T>(data: T) : Resource<T>(data)`
        *   `class Error<T>(message: String, data: T? = null) : Resource<T>(data, message)`
        *   `class Loading<T> : Resource<T>()`

---

## MVVM Architecture: ViewModel and ViewModel Factory

This section covers the core of the MVVM architectural pattern in the app: the `ViewModel` for managing UI-related data and logic, and the `ViewModelProvider.Factory` for instantiating the `ViewModel`.

### Understanding MVVM

*   **Model:** Manages all data-related activities, including local data sources (Room Database) and remote data sources (Retrofit API).
*   **View:** Handles all UI-related activities, such as layout design and managing UI components within fragments or activities.
*   **ViewModel:** Acts as a mediator between the View and the Model. It manages UI-related data, survives configuration changes (like screen rotations), and holds business logic for the UI.

### News ViewModel (`NewsViewModel.kt`)

The `NewsViewModel` contains the logic for fetching and processing news data for the UI.

1.  **`NewsViewModel.kt`:**
    *   Create a new class named `NewsViewModel` in the `ui` package.
    *   Its constructor takes `app: Application` and `newsRepository: NewsRepository`, and it extends `AndroidViewModel(app)`.
    *   **Live Data & State Variables:** Declares `MutableLiveData<Resource<NewsResponse>>` for headlines and search results, along with pagination-related variables (`headlinePage`, `headlineResponse`, `searchNewsPage`, etc.).
    *   **`internetConnection()` function:** A private utility function to check for active internet connectivity using `ConnectivityManager`.
    *   **`handleHeadlineResponse(response: Response<NewsResponse>): Resource<NewsResponse>`:** Processes the raw API response, increments page numbers, concatenates articles for pagination, and returns appropriate `Resource.Success` or `Resource.Error`.
    *   **`headlinesInternet(countryCode: String)` (Suspend Function):** Posts `Resource.Loading`, checks internet, calls `newsRepository.getHeadlines()`, handles response, and posts to `headlines` `LiveData`. Includes a `catch` block for exceptions.
    *   **`searchNewsInternet(searchQuery: String)` (Suspend Function):** Similar logic to `headlinesInternet`, but for searching news.
    *   **`getHeadlines(countryCode: String)` and `searchNews(searchQuery: String)`:** Launch coroutines in `viewModelScope` to call the respective internet functions.
    *   **`init` Block:** Calls `getHeadlines("us")` when the ViewModel is first created.

### News ViewModel Provider Factory (`NewsViewModelProviderFactory.kt`)

A `ViewModelProvider.Factory` is needed because `NewsViewModel` has a custom constructor.

1.  **`NewsViewModelProviderFactory.kt`:**
    *   Create a new class named `NewsViewModelProviderFactory` in the `ui` package.
    *   Its constructor takes `app: Application` and `newsRepository: NewsRepository`.
    *   It extends `ViewModelProvider.Factory`.
    *   **`create(modelClass: Class<T>): T` function:** Overrides `create` to instantiate and return a `NewsViewModel` instance, passing the `Application` and `NewsRepository`.

### Connecting in `NewsActivity.kt`

The `NewsActivity` serves as the single activity in the app and hosts the `NavHostFragment`. It needs to set up the `ViewModel` and `NavController`.

1.  **`NewsActivity.kt`:**
    *   Declare `lateinit var viewModel: NewsViewModel`.
    *   Inside `onCreate()`:
        *   **Setup `ViewModel`:** Initialize `ArticleDatabase`, `NewsRepository`, and `NewsViewModelProviderFactory`. Then, initialize `viewModel` using `ViewModelProvider(this, viewModelProviderFactory).get(NewsViewModel::class.java)`.
        *   **Setup `NavController`:** Find the `NavHostFragment` and get its `NavController`. Set up the `BottomNavigationView` with the `NavController` using `binding.bottomNavigationView.setupWithNavController(navController)`.

---

## User Interface: Fragment Implementation

This section is the final step, focusing on implementing the UI logic within each fragment, connecting them to the ViewModel, and handling user interactions.

### General Fragment Setup

For all fragments (`ArticleFragment`, `HeadlinesFragment`, `FavoriteFragment`, `SearchFragment`):

*   Remove boilerplate code from the fragment templates.
*   Set up `FragmentBinding` in `onViewCreated()` for easy access to UI components.
*   Initialize the `NewsViewModel` instance (typically from the `activityViewModel` scope) by casting `activity` to `NewsActivity`.

### 1. Article Fragment (`ArticleFragment.kt`)

This fragment displays a full news article within a web view and allows saving it to favorites.

*   **Variables:** `private lateinit var viewModel: NewsViewModel`, `private val args: ArticleFragmentArgs by navArgs()`.
*   **`onViewCreated()`:**
    *   Initialize `viewModel` and get the `article` from `args.article`.
    *   **WebView Setup:** Set `webViewClient = WebViewClient()` and load `article.url`.
    *   **Floating Action Button (FAB) Setup:** On click, call `viewModel.upsert(article)` to save, and show a `Snackbar` confirmation.

### 2. Headlines Fragment (`HeadlinesFragment.kt`)

This fragment displays a paginated list of top news headlines and handles error states.

*   **Variables:** `private lateinit var viewModel: NewsViewModel`, `private lateinit var newsAdapter: NewsAdapter`, and flags for pagination (`isError`, `isLoading`, `isLastPage`, `isScrolling`).
*   **Helper Functions (reusable logic for progress, error, and pagination):**
    *   `hideProgressBar()`, `showProgressBar()`, `hideErrorMessage()`, `showErrorMessage(message: String)`.
    *   **`setupPagination()`:** Creates a `RecyclerView.OnScrollListener` to detect end-of-scroll for pagination, calling `viewModel.getHeadlines("us")` when `shouldPaginate` is true.
    *   **`setupHeadlinesRecyclerView()`:** Initializes `newsAdapter`, sets `LinearLayoutManager`, and adds the `scrollListener`.
*   **`onViewCreated()`:**
    *   Initialize error UI components, `viewModel`, and call `setupHeadlinesRecyclerView()`.
    *   **Item Click Listener:** `newsAdapter.setOnItemClickListener` to navigate to `ArticleFragment` via `findNavController().navigate(...)` with the `Article` object in a `Bundle`.
    *   **Observe ViewModel `headlines` LiveData:** `viewModel.headlines.observe(...)` handles `Resource.Success` (updates adapter, calculates `totalpages`, `isLastPage`), `Resource.Error` (shows error message), and `Resource.Loading` (shows progress bar).
    *   **Retry Button Click:** Calls `viewModel.getHeadlines("us")`.

### 3. Favorite Fragment (`FavoriteFragment.kt`)

This fragment displays saved articles and implements swipe-to-delete functionality.

*   **Variables:** `private lateinit var viewModel: NewsViewModel`, `private lateinit var newsAdapter: NewsAdapter`.
*   **`setupFavoriteRecyclerView()`:** Initializes `newsAdapter` and sets `LinearLayoutManager`. (No pagination listener needed here).
*   **`onViewCreated()`:**
    *   Initialize `viewModel` and call `setupFavoriteRecyclerView()`.
    *   **Item Click Listener:** Same as Headlines Fragment (navigates to `ArticleFragment`).
    *   **Swipe-to-Delete (`ItemTouchHelper`):**
        *   Create an `ItemTouchHelper.SimpleCallback` overriding `onMove()` (returns false) and `onSwiped()`.
        *   In `onSwiped()`, get the swiped `article`, call `viewModel.deleteArticle(article)`, and show a `Snackbar` with an "UNDO" action that calls `viewModel.upsert(article)` if clicked.
        *   Attach `ItemTouchHelper` to `binding.recyclerFavorite`.
    *   **Observe ViewModel Favorite News:** `viewModel.getFavoriteNews().observe(...)` to update `newsAdapter.differ.submitList` with the latest favorite articles.

### 4. Search Fragment (`SearchFragment.kt`)

This fragment allows users to search for news articles with real-time results and pagination.

*   **Variables:** Similar to `HeadlinesFragment` (viewModel, adapter, error UI components).
*   **Helper Functions:** `hideProgressBar()`, `showProgressBar()`, `hideErrorMessage()`, `showErrorMessage()` (adjusted for search). `setupPagination()` (calls `viewModel.searchNews`). `setupSearchRecyclerView()`.
*   **`onViewCreated()`:**
    *   Initialize error UI components, `viewModel`, and call `setupSearchRecyclerView()`.
    *   **Item Click Listener:** Same as Headlines Fragment (navigates to `ArticleFragment`).
    *   **Search Text Listener (Debounce):** Uses a `Job` for coroutine management. `binding.etSearch.addTextChangedListener` cancels previous jobs and launches a new coroutine with a `delay(Constants.SEARCH_NEWS_TIME_DELAY)` before calling `viewModel.searchNews()`.
    *   **Observe ViewModel `searchNews` LiveData:** `viewModel.searchNews.observe(...)` handles `Resource.Success`, `Resource.Error`, and `Resource.Loading` states, similar to `HeadlinesFragment`.
    *   **Retry Button Click:** Calls `viewModel.searchNews()` if search text is not empty.

### Running the Application

After implementing all the fragments and connecting them to the ViewModel and navigation, ensure to resolve any remaining layout inclusion errors by correctly mentioning the external layouts in the fragment XML files. The app should now run, displaying headlines, allowing article viewing, saving/managing favorites, and searching for news. Keep in mind that some articles from the API might be null, leading to potential crashes, so robust null-safety handling is recommended.

This concludes the comprehensive News App series, providing a solid foundation in modern Android development practices.