# News App in Android Studio using Kotlin ｜ Part 4 - Adapter & Repository

Welcome back! In this video, we continue building our news application. In the previous part, we successfully set up the Room Database. If you haven't watched that video yet, it's highly recommended to do so before proceeding, as it provides crucial context for this session. This part focuses on implementing the **Repository** and **Adapter** components, which are vital for data handling and UI presentation in our app.

## News Repository

The term "repository" generally refers to a place where something is deposited or stored. In our Android application, the `NewsRepository` will serve as a single source of truth for data. It mediates between different data sources, such as our remote News API (accessed via Retrofit) and our local Room Database.

### Creating the NewsRepository Class

1.  Open Android Studio.
2.  Right-click on the `repository` package and create a new Kotlin class named `NewsRepository`.

Inside `NewsRepository`, we'll integrate both the `ArticleDatabase` (Room) and the `RetrofitInstance` (News API) that we set up previously. The repository will contain functions that delegate operations to either the database or the API, abstracting the data source from the rest of the application.

```kotlin
// Inside NewsRepository class
class NewsRepository(
    val db: ArticleDatabase // Property to hold an instance of ArticleDatabase
) {
    // ... repository functions will be defined here
}
```

We will implement five key functions within `NewsRepository`, which primarily call methods already defined in our `NewsAPI` interface (for network operations) and `ArticleDao` (for database operations).

#### 1. `getHeadlines` Function

This function is responsible for fetching news headlines from the remote API.

*   **Purpose:** To retrieve top headlines based on a specified country code and page number.
*   **Parameters:** `countryCode` (String) and `pageNumber` (Int).
*   **Details:**
    *   It's a `suspend` function, ensuring that the network operation runs on a background thread, preventing UI blocking.
    *   It calls the `getHeadlines` method from the `NewsAPI` interface, which is accessed through the `RetrofitInstance`. This establishes a chain: `NewsRepository` -> `RetrofitInstance` -> `NewsAPI` interface.

```kotlin
// Example structure (simplified, actual code would involve Retrofit calls)
suspend fun getHeadlines(countryCode: String, pageNumber: Int): Response<NewsResponse> {
    return RetrofitInstance.api.getHeadlines(countryCode, pageNumber)
}
```

#### 2. `searchNews` Function

Similar to `getHeadlines`, this function fetches news based on a search query.

*   **Purpose:** To search for news articles matching a specific query.
*   **Parameters:** `searchQuery` (String) and `pageNumber` (Int).
*   **Details:**
    *   Also a `suspend` function.
    *   It calls the `searchForNews` method from the `NewsAPI` interface via `RetrofitInstance`.

```kotlin
// Example structure
suspend fun searchNews(searchQuery: String, pageNumber: Int): Response<NewsResponse> {
    return RetrofitInstance.api.searchForNews(searchQuery, pageNumber)
}
```

#### 3. `upsert` Function (Database Operation)

This function handles inserting or updating articles in the local database.

*   **Purpose:** To save an article to the local Room database.
*   **Parameters:** `article` (Article).
*   **Details:**
    *   It calls the `upsert` method directly from the `ArticleDao` (which is part of our `ArticleDatabase` instance `db`).
    *   No complex logic is implemented here; it merely delegates the call to the DAO.

```kotlin
// Example structure
suspend fun upsert(article: Article) = db.getArticleDao().upsert(article)
```

#### 4. `getAllArticles` Function (Database Operation)

This function retrieves all saved articles from the local database.

*   **Purpose:** To get all articles marked as "favorite" or saved in the database.
*   **Parameters:** None.
*   **Details:**
    *   It calls the `getAllArticles` method from `ArticleDao`.

```kotlin
// Example structure
fun getAllArticles() = db.getArticleDao().getAllArticles()
```

#### 5. `deleteArticle` Function (Database Operation)

This function removes a specific article from the local database.

*   **Purpose:** To delete an article from the local Room database.
*   **Parameters:** `article` (Article).
*   **Details:**
    *   It calls the `deleteArticle` method from `ArticleDao`.

```kotlin
// Example structure
suspend fun deleteArticle(article: Article) = db.getArticleDao().deleteArticle(article)
```

With these functions implemented, our `NewsRepository` is complete, providing a clean API for accessing and managing news data.

## News Adapter for RecyclerView

Our news application uses `RecyclerView` in various fragments (e.g., Breaking News, Search News, Saved News) to display lists of articles. To efficiently populate and update these `RecyclerViews`, we need a custom `Adapter`.

### Creating the `NewsAdapter` Class

1.  Right-click on the `adapters` package and create a new Kotlin class named `NewsAdapter`.

The `NewsAdapter` class will extend `RecyclerView.Adapter<NewsAdapter.ArticleViewHolder>`, which requires implementing specific methods and defining an inner `ViewHolder` class.

### `ArticleViewHolder` Inner Class

The `ArticleViewHolder` is an inner class within `NewsAdapter`. Its primary purpose is to hold references to the UI components within a single item layout (e.g., `item_news.xml`), avoiding repetitive `findViewById` calls, which can be performance-intensive. Being an inner class, it can access members of the outer `NewsAdapter` class.

```kotlin
// Inside NewsAdapter class
inner class ArticleViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
    // Declare UI components here
    val articleImage: ImageView = itemView.findViewById(R.id.articleImage)
    val articleSource: TextView = itemView.findViewById(R.id.articleSource)
    val articleTitle: TextView = itemView.findViewById(R.id.articleTitle)
    val articleDescription: TextView = itemView.findViewById(R.id.articleDescription)
    val articleDateTime: TextView = itemView.findViewById(R.id.articleDateTime)
}
```

### `DiffUtil` and `AsyncListDiffer`

Before implementing the core adapter functions, we set up `DiffUtil` and `AsyncListDiffer`. These are crucial for efficiently updating the contents of a `RecyclerView` without refreshing the entire data set, which significantly improves performance and user experience. They work by calculating the differences between two lists on a background thread.

1.  **`DiffUtil.ItemCallback` Implementation:**
    We define an anonymous object that implements `DiffUtil.ItemCallback<Article>`. This interface has two key methods:
    *   `areItemsTheSame(oldItem: Article, newItem: Article)`: Checks if two items represent the same object. For articles, we check if their `url` property is the same, as the URL uniquely identifies an article. This helps `DiffUtil` determine if an item has been moved or if it's a new item.
    *   `areContentsTheSame(oldItem: Article, newItem: Article)`: Checks if the content of two items is the same. Here, we check if the entire `Article` objects are identical. This helps `DiffUtil` determine if an item's content has changed, triggering a specific update animation rather than a full refresh.

    ```kotlin
    // Inside NewsAdapter class
    private val differCallback = object : DiffUtil.ItemCallback<Article>() {
        override fun areItemsTheSame(oldItem: Article, newItem: Article): Boolean {
            return oldItem.url == newItem.url // Unique identifier for an article
        }

        override fun areContentsTheSame(oldItem: Article, newItem: Article): Boolean {
            return oldItem == newItem // Checks if the content of the two items is the same
        }
    }
    ```

2.  **`AsyncListDiffer` Instance:**
    We then create an instance of `AsyncListDiffer` using the `differCallback`. This component is responsible for dispatching updates to the `RecyclerView` adapter after calculating differences on a background thread.

    ```kotlin
    // Inside NewsAdapter class
    val differ = AsyncListDiffer(this, differCallback)
    ```

### Adapter Functions Implementation

With `ArticleViewHolder` and `AsyncListDiffer` set up, we can implement the three abstract methods required by `RecyclerView.Adapter`:

#### 1. `onCreateViewHolder(parent: ViewGroup, viewType: Int)`

*   **Purpose:** To inflate the item layout (`item_news.xml`) and create a new `ArticleViewHolder` instance.
*   **Details:** It uses `LayoutInflater` to inflate the `item_news` layout and passes the resulting `View` to the `ArticleViewHolder` constructor.

```kotlin
override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ArticleViewHolder {
    return ArticleViewHolder(
        LayoutInflater.from(parent.context).inflate(
            R.layout.item_news,
            parent,
            false
        )
    )
}
```

#### 2. `getItemCount()`

*   **Purpose:** To return the total number of items in the list.
*   **Details:** It simply returns the size of the `currentList` managed by `AsyncListDiffer`.

```kotlin
override fun getItemCount(): Int {
    return differ.currentList.size
}
```

#### 3. `onBindViewHolder(holder: ArticleViewHolder, position: Int)`

*   **Purpose:** To bind the data of a specific `Article` object to the UI components within the `ArticleViewHolder` at a given `position`.
*   **Details:**
    *   It retrieves the `Article` object from `differ.currentList` at the current `position`.
    *   It initializes all the `ArticleViewHolder`'s UI components with data from the `Article` object.
    *   **Image Loading:** We use the Glide library to efficiently load article images from their URLs into the `articleImage` `ImageView`.
    *   **Text Binding:** Source name, title, description, and published date are set to their respective `TextView` components.
    *   **Click Listener:** An `OnClickListener` is set on the entire `itemView` within the `ViewHolder`. When an item is clicked, it triggers a callback defined by `onItemClickListener`.

```kotlin
import com.bumptech.glide.Glide // Don't forget to import Glide

override fun onBindViewHolder(holder: ArticleViewHolder, position: Int) {
    val article = differ.currentList[position]
    holder.itemView.apply {
        Glide.with(this).load(article.urlToImage).into(holder.articleImage)
        holder.articleSource.text = article.source?.name
        holder.articleTitle.text = article.title
        holder.articleDescription.text = article.description
        holder.articleDateTime.text = article.publishedAt

        setOnClickListener {
            onItemClickListener?.let { click ->
                click(article)
            }
        }
    }
}
```

### `onItemClickListener` Setup

To allow other fragments or activities to react to item clicks, we declare a nullable function type variable `onItemClickListener` and a public function to set it.

```kotlin
// Inside NewsAdapter class
private var onItemClickListener: ((Article) -> Unit)? = null

fun setOnItemClickListener(listener: (Article) -> Unit) {
    onItemClickListener = listener
}
```

This `setOnItemClickListener` function allows external classes to provide their own logic for handling item click events, making the adapter reusable across different screens. With all these components, our `NewsAdapter` class is complete and ready to display news articles.

## Resource Sealed Class

The `Resource` sealed class is a prerequisite for our upcoming `ViewModel` implementation. It represents different states that can occur when fetching data, especially from remote sources.

### Creating the `Resource` Sealed Class

1.  Right-click on the `utils` package and create a new Kotlin **sealed class** named `Resource`.

### What is a Sealed Class?

A `sealed class` in Kotlin allows you to restrict the hierarchy of a class. All direct subclasses must be defined within the same file as the sealed class itself. This is particularly useful for representing a closed set of states, like the outcomes of a data fetching operation.

Our `Resource` class will represent three distinct states: `Success`, `Error`, and `Loading`. It uses a generic type parameter `T` to signify the type of data being handled (e.g., `NewsResponse` or a list of `Article` objects).

```kotlin
sealed class Resource<T>(
    val data: T? = null,
    val message: String? = null
) {
    class Success<T>(data: T) : Resource<T>(data)
    class Error<T>(message: String, data: T? = null) : Resource<T>(data, message)
    class Loading<T> : Resource<T>()
}
```

### Understanding the `Resource` States:

*   **`Resource` (Base Sealed Class):**
    *   `data: T? = null`: A nullable property to hold the actual result data of type `T`. This will be populated in `Success` and optionally in `Error` states.
    *   `message: String? = null`: A nullable property to store an error message, used primarily in the `Error` state.

*   **`Success<T>(data: T) : Resource<T>(data)`:**
    *   A subclass representing a successful operation.
    *   It takes the `data` of type `T` in its constructor and passes it to the base `Resource` class.

*   **`Error<T>(message: String, data: T? = null) : Resource<T>(data, message)`:**
    *   A subclass representing an operation that resulted in an error.
    *   It takes an error `message` and an optional `data` parameter (in case partial data is available even with an error). Both are passed to the base `Resource` class.

*   **`Loading<T> : Resource<T>()`:**
    *   A subclass indicating that an operation is currently in progress.
    *   It has no specific properties, as its sole purpose is to signal a loading state.

This `Resource` class is incredibly powerful for handling UI states related to asynchronous operations. While some concepts like `DiffUtil` or `sealed classes` might seem complex initially, their importance will become clear as we integrate them into the `ViewModel` and observe their benefits in creating a robust and responsive UI.

## Conclusion

In this video, we have successfully implemented the `NewsRepository` for abstracting data sources and the `NewsAdapter` for efficiently displaying news articles in our `RecyclerViews`. We also introduced the `Resource` sealed class, a foundational element for robust state management.

In the next video, we will set up the `ViewModel` class, which will tie all these components together and allow us to manage UI-related data in a lifecycle-aware manner. Stay tuned!