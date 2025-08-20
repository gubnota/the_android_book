# News App in Android Studio using Kotlin ｜ Part 5 - ViewModel & Factory

Welcome back! In this part of our News App series, we dive deep into the crucial components of the MVVM (Model-View-ViewModel) architecture: the ViewModel and ViewModel Factory. This video builds upon our previous setup of the adapter and repository, so ensure you're familiar with those before proceeding. Understanding the ViewModel is vital as it forms the backbone of our application's logic and data management.

## Understanding ViewModel in MVVM

Before we create our ViewModel, let's quickly refresh our understanding of the MVVM architectural pattern. We've previously discussed this in detail, but a brief recap will be beneficial:

*   **View**: This component is responsible for all UI-related activities. It handles the design, displays information, and manages user interactions within fragments or activities. It observes the ViewModel for data changes.
*   **Model**: The Model manages all data-related activities. This includes setting up databases (local like Room, or remote like Retrofit) and providing raw data.
*   **ViewModel**: The ViewModel acts as a mediator between the View and the Model. It manages UI-related data, handles all the logical parts of the application, and prepares data for the View. Crucially, it survives configuration changes (like screen rotations), ensuring data persistence.

## Creating the NewsViewModel Class

We will create our `NewsViewModel` class within the `ui` package. You have the option to create a dedicated package for it if you prefer.

Right-click on the `ui` package, create a new Kotlin class, and name it `NewsViewModel`. This class will extend `AndroidViewModel` and take `Application` and `NewsRepository` as parameters in its constructor.

```kotlin
class NewsViewModel(
    application: Application,
    val newsRepository: NewsRepository
) : AndroidViewModel(application) {
    // ...
}
```

This `NewsViewModel` will house approximately ten functions, embodying a significant portion of our app's core logic.

### Declaring Required Variables

The first step is to declare all the necessary variables that our ViewModel will manage. These are primarily `MutableLiveData` objects to allow observation by the UI, along with other state-tracking variables for pagination and search.

*   **`headlines`**: A `MutableLiveData` of type `Resource<NewsResponse>`. This will be used for displaying general news headlines. The `Resource` class (which we created earlier) wraps the data with status (Loading, Success, Error).
*   **`headlinesPage`**: An `Int` to track the current page number for headline pagination.
*   **`headlinesResponse`**: A `NewsResponse?` to store the last successfully received response for headlines, aiding in merging paginated results.
*   **`searchNews`**: A `MutableLiveData` of type `Resource<NewsResponse>`. This will display search results.
*   **`searchNewsPage`**: An `Int` to track the current page number for search result pagination.
*   **`searchNewsResponse`**: A `NewsResponse?` to store the last received response for search results, similar to `headlinesResponse`.
*   **`newSearchQuery`**: A `String` to store the current search query entered by the user.
*   **`oldSearchQuery`**: A `String` to store the previous search query, used for determining if a new search has begun.

```kotlin
val headlines: MutableLiveData<Resource<NewsResponse>> = MutableLiveData()
var headlinesPage = 1
var headlinesResponse: NewsResponse? = null

val searchNews: MutableLiveData<Resource<NewsResponse>> = MutableLiveData()
var searchNewsPage = 1
var searchNewsResponse: NewsResponse? = null
var newSearchQuery: String? = null
var oldSearchQuery: String? = null
```

### Handling Network Responses

We'll implement two core functions to process raw `Response` objects from network requests into our `Resource` wrapper, handling success, error, and pagination logic.

#### `handleHeadlinesResponse` Function

This function processes the `Response<NewsResponse>` received for headlines:

*   It first checks if the network request was successful (`response.isSuccessful`).
*   If successful:
    *   It increments `headlinesPage`.
    *   If `headlinesResponse` is `null` (first load), it assigns the `resultResponse` directly.
    *   Otherwise, it merges new articles from `resultResponse` with existing articles in `headlinesResponse` to support pagination.
    *   Finally, it returns `Resource.Success` containing the updated `headlinesResponse`.
*   If not successful, it returns `Resource.Error` with the error message from the response body.

#### `handleSearchNewsResponse` Function

This function is similar to `handleHeadlinesResponse` but includes logic specific to search queries:

*   It checks for successful network request.
*   If successful:
    *   It checks if `searchNewsResponse` is `null` OR if the `newSearchQuery` has changed from `oldSearchQuery`. If either is true, it indicates a new search or first search, so it resets `searchNewsPage` to `1`, updates `oldSearchQuery` to `newSearchQuery`, and assigns the `resultResponse` directly to `searchNewsResponse`.
    *   Otherwise (continuation of existing search), it increments `searchNewsPage` and merges new articles with the existing ones in `searchNewsResponse`.
    *   It returns `Resource.Success` with the updated `searchNewsResponse`.
*   If not successful, it returns `Resource.Error` with the error message.

### Database Operations

The ViewModel facilitates interaction with the local database (Room) via the `NewsRepository`.

#### `addToFavorite` Function

This function adds an `Article` to the local favorites database:

*   It takes an `Article` object as a parameter.
*   It utilizes `viewModelScope.launch`, a coroutine builder that ensures the coroutine is automatically cancelled when the ViewModel is cleared or destroyed, managing the coroutine lifecycle.
*   Inside the coroutine, it calls the `upsert` method on `newsRepository`, which handles both inserting a new article or updating an existing one.

```kotlin
fun addToFavorite(article: Article) = viewModelScope.launch {
    newsRepository.upsert(article)
}
```

#### `getFavoriteNews` Function

This function retrieves all favorited articles from the database:

*   It has no parameters.
*   It simply calls the `getFavoriteNews` method from the `newsRepository`. This method typically returns a `LiveData` stream of articles, allowing the UI to observe changes.

#### `deleteArticle` Function

Similar to `addToFavorite`, this function deletes an article from the favorites:

*   It takes an `Article` object as a parameter.
*   It calls the `deleteArticle` method on `newsRepository` within a `viewModelScope.launch` block.

### Internet Connectivity Check

A crucial utility function to determine network availability.

#### `internetConnection` Function

This function checks if the device has an active internet connection:

*   It retrieves the `ConnectivityManager` system service.
*   It gets the `NetworkCapabilities` of the currently active network.
*   It uses a safe call (`?.`) and `run` extension function to ensure code execution only if `NetworkCapabilities` is non-null.
*   It uses a `when` expression to check for common transport types (Wi-Fi, Cellular, Ethernet). If any are available, it returns `true`; otherwise, `false`.

```kotlin
fun internetConnection(): Boolean {
    val connectivityManager = getApplication<Application>().getSystemService(
        Context.CONNECTIVITY_SERVICE
    ) as ConnectivityManager
    val activeNetwork = connectivityManager.activeNetwork ?: return false
    val capabilities = connectivityManager.getNetworkCapabilities(activeNetwork) ?: return false
    return when {
        capabilities.hasTransport(TRANSPORT_WIFI) -> true
        capabilities.hasTransport(TRANSPORT_CELLULAR) -> true
        capabilities.hasTransport(TRANSPORT_ETHERNET) -> true
        else -> false
    }
}
```

### Fetching Data with Internet Check

These suspend functions handle the actual data fetching from the repository, incorporating loading states and internet connectivity checks.

#### `headlinesInternet` Function

This `suspend` function fetches news headlines based on a country code:

*   It first posts `Resource.Loading` to the `headlines` `LiveData` to indicate that a network request is in progress.
*   It calls `internetConnection()` to check for connectivity.
*   If there's an internet connection:
    *   It fetches headlines from the `newsRepository`.
    *   It processes the response using `handleHeadlinesResponse` and posts the result (`Resource.Success` or `Resource.Error`) to the `headlines` `LiveData`.
*   If there's no internet connection, it immediately posts `Resource.Error("No internet connection")`.
*   A `try-catch` block handles exceptions:
    *   `IOException` indicates a network issue (e.g., "Unable to connect").
    *   Any other exception results in a general "No signal" error.

#### `searchNewsInternet` Function

This `suspend` function is very similar to `headlinesInternet` but for search results:

*   It updates the `newSearchQuery` variable with the provided `searchQuery`.
*   Posts `Resource.Loading` to `searchNews` `LiveData`.
*   Checks for internet connection.
*   If connected, fetches search news from `newsRepository`, processes with `handleSearchNewsResponse`, and posts the result to `searchNews`.
*   If not connected, posts `Resource.Error("No internet connection")`.
*   Includes the same exception handling for `IOException` and other general exceptions.

### Public Data Fetching Functions

These non-suspend functions serve as the public API for the ViewModel, allowing the UI to trigger data fetches. They launch the corresponding `_Internet` suspend functions within `viewModelScope.launch`.

#### `getHeadlines` Function

*   Takes `countryCode` as a parameter.
*   Launches a coroutine in `viewModelScope`.
*   Calls the `headlinesInternet` suspend function with the provided `countryCode`.

#### `searchNews` Function

*   Takes `searchQuery` as a parameter.
*   Launches a coroutine in `viewModelScope`.
*   Calls the `searchNewsInternet` suspend function with the provided `searchQuery`.

#### `init` Block

To ensure that headlines are fetched as soon as the ViewModel is initialized, we call `getHeadlines` inside the `init` block:

```kotlin
init {
    getHeadlines("us") // Fetch headlines for the US on startup
}
```

With all these functions, our `NewsViewModel` class is now ready!

## Creating the NewsViewModelProviderFactory

The `ViewModelProvider.Factory` is essential when your ViewModel has constructor parameters (like `Application` and `NewsRepository` in our case). It tells the `ViewModelProvider` how to instantiate your ViewModel.

Create a new Kotlin class in the `ui` package called `NewsViewModelProviderFactory`.

```kotlin
class NewsViewModelProviderFactory(
    val app: Application,
    val newsRepository: NewsRepository
) : ViewModelProvider.Factory {

    override fun <T : ViewModel> create(modelClass: Class<T>): T {
        if (modelClass.isAssignableFrom(NewsViewModel::class.java)) {
            @Suppress("UNCHECKED_CAST")
            return NewsViewModel(app, newsRepository) as T
        }
        throw IllegalArgumentException("Unknown ViewModel class")
    }
}
```

*   It takes `Application` and `NewsRepository` as parameters, which it will then pass to the `NewsViewModel`'s constructor.
*   It extends `ViewModelProvider.Factory`.
*   The `create` method is overridden. This method is called by the `ViewModelProvider` to get an instance of the ViewModel.
    *   Inside `create`, we check if the requested `modelClass` is assignable from `NewsViewModel`.
    *   If it is, we return a new instance of `NewsViewModel`, passing in our `app` and `newsRepository` dependencies.
    *   The `as T` cast ensures the returned instance matches the generic type `T` requested by the `ViewModelProvider`.
    *   If the class is not `NewsViewModel`, an `IllegalArgumentException` is thrown.

Our `NewsViewModelProviderFactory` is now also complete.

## Setting up ViewModel and NavController in NewsActivity

Finally, we integrate our ViewModel and set up the `NavController` in `NewsActivity`.

Open `NewsActivity.kt`.

### ViewModel Setup

First, declare a variable for `newsViewModel`:

```kotlin
lateinit var newsViewModel: NewsViewModel
private lateinit var binding: ActivityNewsBinding // Assuming you use view binding
```

Inside the `onCreate` method (after setting up view binding), initialize the ViewModel:

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    binding = ActivityNewsBinding.inflate(layoutInflater)
    setContentView(binding.root)

    // Setup ViewModel
    val newsRepository = NewsRepository(ArticleDatabase(this))
    val viewModelProviderFactory = NewsViewModelProviderFactory(application, newsRepository)
    newsViewModel = ViewModelProvider(this, viewModelProviderFactory)[NewsViewModel::class.java]

    // ... NavController setup
}
```

Let's break down these lines:

1.  `val newsRepository = NewsRepository(ArticleDatabase(this))`: We create an instance of `NewsRepository`, providing it with an `ArticleDatabase` instance (which requires a `Context`, so we pass `this` for the activity context).
2.  `val viewModelProviderFactory = NewsViewModelProviderFactory(application, newsRepository)`: We create an instance of our custom factory, passing the `application` context and the `newsRepository`.
3.  `newsViewModel = ViewModelProvider(this, viewModelProviderFactory)[NewsViewModel::class.java]`: This is where the magic happens.
    *   `ViewModelProvider(this, viewModelProviderFactory)`: We create a `ViewModelProvider`. The first parameter (`this`) indicates the lifecycle owner (our `NewsActivity`). The second parameter is our custom `viewModelProviderFactory`, which tells the `ViewModelProvider` how to create `NewsViewModel`.
    *   `[NewsViewModel::class.java]`: We specify the class of the ViewModel we want to retrieve.

This setup ensures that `newsViewModel` is created with its required dependencies (`NewsRepository` and `ArticleDatabase`) and correctly scoped to the `NewsActivity`'s lifecycle. The use of the `ViewModelProviderFactory` is particularly beneficial for providing custom creation logic, which is crucial for dependency injection and testing.

### NavController Setup

Next, we set up the `NavController` for our `BottomNavigationView` to enable navigation between fragments.

```kotlin
// ... ViewModel setup

// Setup NavController
val navHostFragment = supportFragmentManager.findFragmentById(R.id.newsNavHostFragment) as NavHostFragment
val navController = navHostFragment.navController
binding.bottomNavigationView.setupWithNavController(navController)
```

Here's what each line does:

1.  `val navHostFragment = supportFragmentManager.findFragmentById(R.id.newsNavHostFragment) as NavHostFragment`: We locate the `NavHostFragment` using its ID (`newsNavHostFragment`) from the `supportFragmentManager`. This fragment hosts our navigation graph.
2.  `val navController = navHostFragment.navController`: We retrieve the `NavController` associated with the `NavHostFragment`. The `NavController` is responsible for managing navigation within our fragments.
3.  `binding.bottomNavigationView.setupWithNavController(navController)`: This critical line links our `BottomNavigationView` with the `NavController`. Now, when you select an item in the bottom navigation bar, it automatically triggers the corresponding navigation action defined in your navigation graph.

With this, our `NewsActivity` is fully configured to use the ViewModel and manage navigation.

## Conclusion

In this part, we successfully implemented the `NewsViewModel` and `NewsViewModelProviderFactory`, handling data fetching, network responses, local database operations, and crucial internet connectivity checks. We also integrated both the ViewModel and `NavController` into our `NewsActivity`. In the next video, we will focus on setting up our fragments, bringing our News App closer to completion. Stay tuned!