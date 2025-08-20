# News App in Android Studio using Kotlin ｜ Part 2 - Retrofit & News API

Welcome back to our News App series! In the [previous video/chapter], we laid the groundwork by covering the prerequisites and designing our application's XML layouts. If you haven't reviewed that yet, it's highly recommended to do so before proceeding, as it sets the stage for the logical implementation we'll tackle now.

This part of the series focuses primarily on the **Retrofit** library and integrating with the **News API**. We'll learn how to connect our Android application to an external API, send requests, and convert the received JSON data into usable Kotlin objects.

## Quick Recap of Part 1

Before diving into new concepts, let's briefly recap the essential steps covered in the previous part:

*   **Gradle Configuration:** Added all necessary dependencies and plugins.
*   **XML Layout Design:** Created all the required XML layouts, including the bottom navigation menu and set up the Navigation Graph.
*   **Manifest Permissions:** Added internet permissions in the Android Manifest file.
*   **Resources Setup:** Included icons in the `drawable` folder, defined colors, set up themes, and organized packages.
*   **API Key Acquisition:** Downloaded the personal API key from the News API website, a crucial step for accessing the news data.

All prerequisites source code can typically be found in the description box of the accompanying video or a linked repository.

## Understanding the News API

To integrate with any API, the first step is always to thoroughly understand its documentation.

### Accessing the News API Documentation

1.  Open the News API website and ensure you are logged in.
2.  Navigate to the **Documentation** section.

Here, you'll observe two primary options for fetching news:
*   **Display All Types of News:** A broader search across all articles.
*   **Display Only Top Headlines:** Focuses on popular and breaking news.

For our application, we'll focus on displaying **top headlines**. This endpoint provides live, top, and breaking headlines for specific countries or categories.

### The Request-Response Model

The core of API interaction is a simple request-response model:
*   We **send a request** to the API via a **URL**.
*   In **response**, the API sends us the **result**, typically in **JSON** format.

### JSON Data Structure Revision

Let's quickly review the structure of **JSON (JavaScript Object Notation)**, which is fundamental for working with APIs:

*   **Square Brackets `[]`:** Represent an **array**. An array is an ordered list of values.
*   **Curly Braces `{}`:** Represent an **object**. An object is an unordered collection of key-value pairs.
*   **Key-Value Pairs:** Inside an object, each piece of data consists of a `key` and a `value` separated by a colon (`:`).
*   **Commas:** Each object within an array, or each key-value pair within an object, is typically separated by a comma (`,`).

### API Response Object Definitions

The News API response provides various objects. Understanding each one is vital for processing the data correctly:

*   **`status`**: Checks if the API request was successful (e.g., "ok") or if an error occurred (e.g., "error" with an error `code` like 404 for "web page not found").
*   **`totalResults`**: The total number of results available for the given request.
*   **`articles`**: An array containing the actual news articles. This is typically the most important part of the response.

Within each `article` object, you'll find other nested objects and values:

*   **`source`**: Contains two values: `id` and `name` of the news source (e.g., "BBC News").
*   **`author`**: The author of the article.
*   **`title`**: The headline of the news article.
*   **`description`**: A summarized version of the news.
*   **`url`**: The URL to the original article.
*   **`urlToImage`**: A URL pointing to an image associated with the article.
*   **`publishedAt`**: The date and time when the article was published.
*   **`content`**: The full content of the news article.

Understanding these fields allows us to extract the relevant information for display in our app.

## Converting JSON to Kotlin Data Classes

The raw JSON data received from the API cannot be directly understood or processed by our Kotlin compiler. We need to convert it into structured Kotlin objects, specifically **data classes**.

### The JSON to Kotlin Class Plugin

Traditionally, creating data classes manually to match complex JSON structures is tedious and error-prone. Fortunately, Android Studio offers a powerful plugin to automate this: **JSON to Kotlin Class**.

#### Plugin Installation:
1.  Open Android Studio.
2.  Go to **File** > **Settings** (or Android Studio > Preferences on macOS).
3.  Navigate to **Plugins`.
4.  In the Marketplace tab, search for "JSON to Kotlin Class".
5.  Click **Install**. You might need to restart Android Studio after installation.

#### Plugin Usage:
This plugin makes our work significantly easier:

1.  **Get JSON Data:**
    *   Go to the News API website.
    *   Copy the **URL** for the "top headlines" endpoint (e.g., `https://newsapi.org/v2/top-headlines?country=us&apiKey=YOUR_API_KEY`).
    *   Paste this URL into a web browser. This will display the raw JSON data.
    *   Select and copy the entire JSON data (`Ctrl+A`, then `Ctrl+C`). It might appear unformatted, but that's fine.

2.  **Generate Kotlin Classes:**
    *   In Android Studio, right-click on the package where you want to create your data classes (e.g., a `models` package).
    *   Select **New** > **Kotlin data class File from JSON**.
    *   In the dialog box, paste the copied JSON data.
    *   Click the **Format** button to make the JSON readable.
    *   The plugin will analyze the JSON and suggest class structures. For our News API response, it will automatically generate three main classes:
        *   One for the top-level objects (`status`, `totalResults`, `articles`).
        *   A second class for the objects nested within `articles` (e.g., `author`, `title`, `description`).
        *   A third class for objects nested within `source` (e.g., `id`, `name`).
    *   Name the main class something descriptive, like `NewsResponse`.
    *   Click **Generate**.

#### Understanding the Generated Classes:

The plugin will generate a set of data classes within your specified package (e.g., `models`):

*   **`NewsResponse` Data Class:** This is the top-level class. It will contain properties like `articles` (as a list), `status`, and `totalResults`.
    *   **Important:** Change the type of the `articles` list to `MutableList`. This makes the list flexible, allowing its contents to be modified later if needed.
*   **`Article` Data Class:** This class represents a single news article and includes properties like `author`, `content`, `description`, `source`, `title`, `url`, `urlToImage`, and `publishedAt`.
*   **`Source` Data Class:** This nested class represents the source of the news and typically contains `id` and `name` properties.

It's crucial to understand that this process only defines the *structure* of the data. The actual news data itself remains live and is retrieved directly from the API endpoint at runtime.

### Attaching Article Data Class to Navigation Graph

When navigating between fragments and passing complex data like an `Article` object, we need to declare an argument in our Navigation Graph:

1.  Open your `news_nav_graph.xml` file.
2.  In the `articleFragment` destination, add an `<argument>` tag.
3.  Set the `name` attribute to `article`.
4.  Set the `argType` attribute to the fully qualified path of your `Article` data class (e.g., `com.example.newsapp.models.Article`).
5.  **Note:** You might encounter a "bug" or warning related to the `name` attribute in Android Studio's Giraffe version. This is a known IDE issue and generally doesn't affect the actual code's functionality.

## Defining Constant Values

For values that remain static and are used frequently throughout your application (like API keys or base URLs), it's good practice to define them as constants.

1.  Create a new Kotlin class named `Constants` inside a `util` package (e.g., `com.example.newsapp.util`).
2.  Inside `Constants`, create a **`companion object`**. A companion object is a singleton object tied to the class, allowing its members to be accessed directly via the class name (e.g., `Constants.API_KEY`). This avoids repeated code.

Here are the key constants we'll define:

*   **`API_KEY`**: Your unique API key obtained from the News API website.
    ```kotlin
    const val API_KEY = "YOUR_NEWS_API_KEY_HERE"
    ```
*   **`BASE_URL`**: The base URL of the News API. This is the root URL for all API requests.
    ```kotlin
    const val BASE_URL = "https://newsapi.org/"
    ```
*   **`SEARCH_NEWS_TIME_DELAY`**: A delay (in milliseconds) for search operations, useful for debouncing consecutive search requests.
    ```kotlin
    const val SEARCH_NEWS_TIME_DELAY = 500L // 500 milliseconds
    ```
*   **`QUERY_PAGE_SIZE`**: The default number of articles to fetch per page for a query.
    ```kotlin
    const val QUERY_PAGE_SIZE = 20
    ```

These constants will be accessible throughout your code, promoting reusability and maintainability.

## Creating the News API Interface

The **Retrofit API interface** defines the structure of your API requests using annotations. It acts as a contract between your app and the API endpoints.

1.  Create a new Kotlin interface named `NewsAPI` inside an `api` package (e.g., `com.example.newsapp.api`).

We need to define two main functions to fetch data:
*   **Top Headlines:** For the `HeadlinesFragment`.
*   **Everything (Search):** For search purposes.

### Defining API Endpoints and Parameters

Retrofit uses annotations to specify HTTP methods and request parameters:

*   **`@GET` Annotation:** Used for HTTP GET requests. The path specified inside `GET()` is the endpoint relative to the `BASE_URL`. For example, `@GET("v2/top-headlines")`.
*   **`suspend` Keyword:** Indicates that the function is a suspend function, meaning it can be paused and resumed. This is crucial for making network requests on a background thread without blocking the main UI thread (used with Kotlin Coroutines).
*   **`@Query` Annotation:** Used to add query parameters to the URL (e.g., `?country=us&apiKey=...`).

#### 1. `getHeadlines` Function (Top Headlines)

This function fetches top headlines and allows customization based on country and pagination:

```kotlin
interface NewsAPI {
    @GET("v2/top-headlines")
    suspend fun getHeadlines(
        @Query("country") countryCode: String = "us", // Default to US
        @Query("page") pageNumber: Int = 1, // Default to page 1
        @Query("apiKey") apiKey: String = API_KEY // Using our constant
    ): Response<NewsResponse>
}
```

**Explanation of Request Parameters:**
*   **`country`**: Filters news by country code (e.g., "us" for USA, "in" for India). A comprehensive list of country codes is available online.
*   **`page`**: Specifies the page number of the results to fetch.
*   **`apiKey`**: Your mandatory API key.
*   **`Response<NewsResponse>`**: The function returns a Retrofit `Response` object containing our `NewsResponse` data class, allowing us to handle both successful responses and errors.

#### 2. `searchNews` Function (Everything)

This function fetches news based on a search query, similar to the "everything" endpoint:

```kotlin
interface NewsAPI {
    // ... getHeadlines function ...

    @GET("v2/everything")
    suspend fun searchNews(
        @Query("q") searchQuery: String, // The keyword to search for
        @Query("page") pageNumber: Int = 1, // Default to page 1
        @Query("apiKey") apiKey: String = API_KEY // Using our constant
    ): Response<NewsResponse>
}
```

**Explanation of Request Parameters:**
*   **`q`**: The keyword(s) to search for (e.g., `stocks`).
*   **`page`**: Specifies the page number.
*   **`apiKey`**: Your mandatory API key.

## Setting up Retrofit Instance

Finally, we need to configure and set up **Retrofit** itself. This involves creating a singleton instance that can be reused throughout the application.

1.  Create a new Kotlin class named `RetrofitInstance` inside your `api` package.
2.  Inside `RetrofitInstance`, create a **`companion object`**. As discussed, this makes the members static and part of a singleton instance.

### Singleton Pattern and Lazy Initialization

*   **Singleton:** The **singleton pattern** ensures that a class has only one instance and provides a global point of access to it. In our case, we only need one Retrofit instance for the entire application.
*   **`by lazy`:** This Kotlin delegate ensures that the Retrofit instance is **lazily initialized**. This means the instance will only be created when it's first accessed, saving resources until it's actually needed. Subsequent accesses will reuse the existing instance.

Here's the setup:

```kotlin
class RetrofitInstance {
    companion object {
        private val retrofit by lazy {
            // 1. Logging Interceptor
            val logging = HttpLoggingInterceptor()
            logging.setLevel(HttpLoggingInterceptor.Level.BODY) // Logs full request and response bodies

            // 2. OkHttpClient with Interceptor
            val client = OkHttpClient.Builder()
                .addInterceptor(logging) // Add the logging interceptor
                .build()

            // 3. Retrofit Builder
            Retrofit.Builder()
                .baseUrl(BASE_URL) // Set the base URL from our Constants
                .addConverterFactory(GsonConverterFactory.create()) // Convert JSON to Kotlin objects
                .client(client) // Set the custom OkHttpClient
                .build()
        }

        // 4. API Interface Implementation
        val api by lazy {
            retrofit.create(NewsAPI::class.java) // Create an implementation of our NewsAPI interface
        }
    }
}
```

**Explanation of Components:**

1.  **`HttpLoggingInterceptor`**: A valuable tool during development, this interceptor logs HTTP request and response details to the Logcat. Setting `Level.BODY` provides comprehensive logging.
2.  **`OkHttpClient`**: Retrofit uses OkHttp for network operations. We create a custom `OkHttpClient` and add our `HttpLoggingInterceptor` to it.
3.  **`Retrofit.Builder`**: This is used to configure and build the Retrofit instance:
    *   `baseUrl(BASE_URL)`: Specifies the base URL for all API calls.
    *   `addConverterFactory(GsonConverterFactory.create())`: Essential for converting JSON responses into our Kotlin data classes (using the GSON library).
    *   `client(client)`: Sets our custom `OkHttpClient` with the logging interceptor.
    *   `build()`: Creates the Retrofit instance.
4.  **`api` Property**: This `by lazy` property creates an implementation of our `NewsAPI` interface using the `retrofit` instance. This `api` object is what we'll use throughout our application to make API calls (e.g., `RetrofitInstance.api.getHeadlines(...)`).

With this, our Retrofit setup is complete, laying the foundation for fetching real-time news data into our Android application.

## Conclusion

In this part of our News App series, we've covered the crucial steps of integrating with the News API using **Retrofit**. We learned how to:

*   Understand and interpret API documentation and JSON structures.
*   Automate the creation of Kotlin data classes from JSON using a powerful plugin.
*   Define essential constant values for API interaction.
*   Structure our API requests using Retrofit's `@GET` and `@Query` annotations in a dedicated interface.
*   Set up a singleton Retrofit instance with lazy initialization for efficient network communication.

In the next video/chapter, we will move on to the **database part**, learning how to store and manage news articles locally within our app. Stay tuned!