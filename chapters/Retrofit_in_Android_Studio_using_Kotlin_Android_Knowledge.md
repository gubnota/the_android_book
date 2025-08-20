# Retrofit in Android Studio using Kotlin ｜ Android Knowledge

Retrofit is a type-safe HTTP client for Android and Java. It simplifies the process of making network requests and handling API communication, acting as a bridge between your application and a web server (API). While network requests might seem complex, Retrofit makes them remarkably straightforward.

## Understanding Core Concepts

Before diving into Retrofit, it's crucial to grasp a few fundamental concepts: APIs, REST APIs, and JSON.

### What is an API?

API stands for **Application Programming Interface**. It provides a set of rules and protocols that allow different applications to communicate with each other. Essentially, an API enables developers to access and utilize functionality from external services within their own applications.

Think of it this way: if you're building an app like a ride-sharing service and need map functionality, you have two choices: either create your own map API (a monumental task!) or simply integrate a pre-existing service like Google Maps API into your application. Google Maps API is an external service provided by Google that your app can use.

APIs can be free or paid, and they power many real-time services we use daily. Examples include:

*   **News API:** Provides the latest news articles.
*   **Weather API:** Delivers real-time weather updates.
*   **Spotify API:** Allows integration with Spotify's music library.

When you create a news application using a News API, you automatically get all the latest news delivered directly to your app, ensuring the information is live and up-to-date.

### What is REST API?

REST stands for **Representational State Transfer**. It's an architectural style for designing networked applications. A REST API is a part of an API that adheres to a set of HTTP-based protocols and principles defining how systems communicate over the internet.

REST APIs primarily use standard **HTTP methods** for various operations:

*   **GET:** Used to **retrieve** data from the server.
*   **POST:** Used to **send** data to the server (e.g., creating a new resource).
*   **PUT:** Used to **update** existing data on the server.
*   **DELETE:** Used to **remove** data from the server.

You might also encounter **Query methods**, which are used to specify particular parameters for a request, allowing you to filter or specify the data you want to retrieve. In most applications, GET and POST methods are the most frequently used.

### What is JSON?

JSON stands for **JavaScript Object Notation**. It is a lightweight data-interchange format. Essentially, JSON is a human-readable format in which data is preserved, whether it's the latest news headlines or weather updates.

The challenge is that programming languages (like Kotlin in Android Studio) cannot directly understand JSON format. Therefore, we need to **convert** it. In technical terms, this conversion process is called **parsing**, or more specifically, **serialization** (converting data to JSON) and **deserialization** (converting JSON back to data).

There are many ways to convert JSON data. In Android development with Retrofit, we commonly use the **Gson library**. Gson dependency will be added to your Android Studio project to facilitate this conversion.

The converted data usually takes the form of a **POJO (Plain Old Java Object)**, or in Kotlin, a **Data Class**. This data class serves as a data model that precisely mirrors the structure of your JSON response.

## Practical Example: Using a Fake API

To understand how Retrofit works in practice, we'll use a popular fake API service: `jsonplaceholder.typicode.com`. This website provides various API endpoints that are excellent for learning and testing.

### Anatomy of an API Request/Response

Let's explore the `/albums` endpoint from `jsonplaceholder.typicode.com/albums`.

When you visit `https://jsonplaceholder.typicode.com/albums`, you'll see a page full of structured data. This is your API response.

#### URL Structure

An API URL typically consists of two main parts:

1.  **Base URL:** The primary domain of the API service.
    *   Example: `https://jsonplaceholder.typicode.com`
2.  **Endpoint:** The specific path that defines the resource you want to access.
    *   Example: `/albums`

Combining them gives you the complete API URL: `https://jsonplaceholder.typicode.com/albums`. In your code, you'll specify the base URL separately from the endpoint, which allows for easier management and reuse.

#### JSON Syntax

The data you receive from an API is usually in JSON format. Let's break down the typical structure of JSON returned by the `/albums` endpoint:

```json
[
  {
    "userId": 1,
    "id": 1,
    "title": "quidem molestiae enim"
  },
  {
    "userId": 1,
    "id": 2,
    "title": "sunt qui excepturi placeat quia"
  },
  // ... many more objects
]
```

*   **Square Brackets `[]`:** Indicate a **JSON Array**. This means the response is a list of items.
*   **Curly Braces `{}`:** Indicate a **JSON Object**. Each object within the array represents a single record (e.g., one album).
*   **Key-Value Pairs `"key": "value"`:** Inside each object, data is organized as key-value pairs, separated by a colon. Both keys and string values are enclosed in double quotes.
    *   Example: `"userId": 1` (where `userId` is the key, and `1` is an integer value).
    *   Example: `"title": "quidem molestiae enim"` (where `title` is the key, and `"quidem molestiae enim"` is a string value).

You can have multiple key-value pairs within an object, and multiple objects within an array.

#### Overall Workflow (Retrofit + JSON)

The complete process of using Retrofit to fetch and display data looks like this:

1.  Your application sends a request to the API server using Retrofit.
2.  The server responds with data in JSON format.
3.  The Gson library (integrated with Retrofit) converts this JSON response into a Kotlin data class (your POJO).
4.  Your application then takes this structured data and displays it, for example, on a `TextView` or `RecyclerView`.

## Implementing Retrofit in Android Studio

Let's walk through the steps to implement Retrofit in an Android Studio project using Kotlin.

### Step 1: Project Setup

1.  Open Android Studio.
2.  Create a new project.
3.  Select the **Empty Activity** template.
4.  Name your project (e.g., `LearnRetrofit`).
5.  Click **Finish**.

### Step 2: Add Dependencies

Open your module-level `build.gradle` file (`app/build.gradle`) and add the following dependencies within the `dependencies { ... }` block. Ensure you replace `latest_version` with the current stable versions.

```gradle
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}

android {
    // ... other configurations
    compileSdk 34 // Change if needed, as per transcript suggestion

    buildFeatures {
        viewBinding true // Enable View Binding
    }

    defaultConfig {
        // ...
    }
    // ...
}

dependencies {
    // Kotlin standard library
    implementation 'androidx.core:core-ktx:1.12.0'
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'com.google.android.material:material:1.11.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'

    // Retrofit
    implementation 'com.squareup.retrofit2:retrofit:2.9.0'
    // Gson Converter for Retrofit
    implementation 'com.squareup.retrofit2:converter-gson:2.9.0'

    // Kotlin Coroutines for async operations (Retrofit works well with coroutines)
    implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.1'
    implementation 'androidx.lifecycle:lifecycle-runtime-ktx:2.6.2'
    implementation 'androidx.lifecycle:lifecycle-livedata-ktx:2.6.2' // For LiveData

    // Testing dependencies
    testImplementation 'junit:junit:4.13.2'
    androidTestImplementation 'androidx.test.ext:junit:1.1.5'
    androidTestImplementation 'androidx.test.espresso:espresso-core:3.5.1'
}
```

After adding dependencies, click **Sync Now** in the top right corner of Android Studio.

### Step 3: Add Permissions

Since your app will access the internet, you need to declare the necessary permissions in your `AndroidManifest.xml` file. Open `app/src/main/AndroidManifest.xml` and add these lines inside the `<manifest>` tag, above the `<application>` tag:

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE" /> <!-- Often covered by ACCESS_NETWORK_STATE, but good to include if needed -->

    <application
        android:allowBackup="true"
        android:dataExtractionRules="@xml/data_extraction_rules"
        android:fullBackupContent="@xml/backup_rules"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.LearnRetrofit"
        tools:targetApi="31">
        <!-- ... your activities -->
    </application>

</manifest>
```

### Step 4: Create Data Classes (POJO/Model)

These classes will represent the structure of your JSON response.

1.  **`AlbumItem.kt`**: Right-click on your package name (e.g., `com.example.learnretrofit`), go to `New` > `Kotlin Class/File`, select `Class`, name it `AlbumItem`, and choose `Data class`.

    ```kotlin
    package com.example.learnretrofit

    import com.google.gson.annotations.SerializedName

    data class AlbumItem(
        @SerializedName("userId") // Maps JSON key "userId" to this property
        val userId: Int,
        @SerializedName("id")     // Maps JSON key "id" to this property
        val id: Int,
        @SerializedName("title")  // Maps JSON key "title" to this property
        val title: String
    )
    ```

    *   `@SerializedName`: This annotation from Gson allows you to map a JSON key (which might differ from your Kotlin property name) to the corresponding data field during serialization and deserialization. This ensures proper conversion.

2.  **`Albums.kt`**: Right-click on your package name, `New` > `Kotlin Class/File`, select `Class`, and name it `Albums`. This class will represent the array of `AlbumItem` objects.

    ```kotlin
    package com.example.learnretrofit

    class Albums : ArrayList<AlbumItem>()
    ```

    This simply states that our `Albums` class is an `ArrayList` containing `AlbumItem` objects, matching the outer array structure of the JSON response.

### Step 5: Create Interface for API Service

This interface defines the API endpoints and the HTTP methods for interacting with them.

1.  **`AlbumService.kt`**: Right-click on your package name, `New` > `Kotlin Class/File`, select `Interface`, and name it `AlbumService`.

    ```kotlin
    package com.example.learnretrofit

    import retrofit2.Response
    import retrofit2.http.GET

    interface AlbumService {

        // Defines a GET request to the "/albums" endpoint
        // It's a suspend function because network calls are asynchronous
        // Returns a Retrofit Response object containing our Albums data
        @GET("/albums")
        suspend fun getAlbums(): Response<Albums>
    }
    ```

    *   `@GET("/albums")`: This annotation tells Retrofit that this method performs an HTTP GET request to the `/albums` endpoint.
    *   `suspend`: Marks the function as a suspend function, enabling it to be called from a coroutine, which is essential for asynchronous network operations.
    *   `Response<Albums>`: This indicates that the function will return a Retrofit `Response` object, which encapsulates the server's response, including headers, status code, and the deserialized `Albums` data.

### Step 6: Set up Retrofit Instance

This object will be responsible for creating and providing the Retrofit instance, configured with our base URL and converter.

1.  **`RetrofitInstance.kt`**: Right-click on your package name, `New` > `Kotlin Class/File`, select `Class`, and name it `RetrofitInstance`.

    ```kotlin
    package com.example.learnretrofit

    import retrofit2.Retrofit
    import retrofit2.converter.gson.GsonConverterFactory

    object RetrofitInstance { // Use an object for a singleton pattern

        // Define the base URL for the API
        private const val BASE_URL = "https://jsonplaceholder.typicode.com"

        // Lazily initialized Retrofit instance
        val retrofit: Retrofit by lazy {
            Retrofit.Builder()
                .baseUrl(BASE_URL)
                .addConverterFactory(GsonConverterFactory.create()) // Use Gson to parse JSON
                .build()
        }

        // Expose our AlbumService through the Retrofit instance
        val albumService: AlbumService by lazy {
            retrofit.create(AlbumService::class.java)
        }
    }
    ```

    *   `object RetrofitInstance`: Creates a singleton object, ensuring only one instance of Retrofit is created throughout the app.
    *   `BASE_URL`: Holds the common part of your API URLs.
    *   `Retrofit.Builder()`: Used to construct the Retrofit client.
    *   `baseUrl()`: Sets the base URL for API requests.
    *   `addConverterFactory(GsonConverterFactory.create())`: Integrates the Gson library with Retrofit, telling it to use Gson for converting JSON responses into Kotlin objects.
    *   `build()`: Creates the Retrofit instance.
    *   `retrofit.create(AlbumService::class.java)`: Creates an implementation of the `AlbumService` interface using the configured Retrofit instance.

### Step 7: Receive and Display Data (in `MainActivity.kt`)

Finally, you'll use LiveData and Coroutines in your `MainActivity` to fetch the data and display it.

1.  Open `activity_main.xml` (in `app/src/main/res/layout`).
2.  Add a `TextView` to display the album titles and give it an ID.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".MainActivity">

        <TextView
            android:id="@+id/titleTextView"
            android:layout_width="0dp"
            android:layout_height="0dp"
            android:scrollbars="vertical"
            android:text="Loading albums..."
            android:textSize="16sp"
            android:padding="16dp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent" />

    </androidx.constraintlayout.widget.ConstraintLayout>
    ```

3.  Open `MainActivity.kt`.

    ```kotlin
    package com.example.learnretrofit

    import android.os.Bundle
    import android.text.method.ScrollingMovementMethod
    import androidx.appcompat.app.AppCompatActivity
    import androidx.lifecycle.Observer
    import androidx.lifecycle.liveData
    import com.example.learnretrofit.databinding.ActivityMainBinding
    import kotlinx.coroutines.Dispatchers

    class MainActivity : AppCompatActivity() {

        private lateinit var binding: ActivityMainBinding

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityMainBinding.inflate(layoutInflater)
            setContentView(binding.root)

            // Enable scrolling for the TextView
            binding.titleTextView.movementMethod = ScrollingMovementMethod()

            // Call the function to get the album data
            getAlbumData()
        }

        private fun getAlbumData() {
            // albumService is obtained from our RetrofitInstance singleton
            val albumService = RetrofitInstance.albumService

            // Use LiveData to execute the network request on a background thread (IO)
            // and observe its result on the main thread.
            val responseLiveData = liveData(Dispatchers.IO) {
                // Make the network call
                val response = albumService.getAlbums()
                // Emit the response to the observers
                emit(response)
            }

            // Observe the LiveData for changes
            responseLiveData.observe(this, Observer { response ->
                // Check if the request was successful
                if (response.isSuccessful) {
                    val albumList = response.body() // Get the list of albums

                    if (albumList != null) {
                        val albumTitles = StringBuilder()
                        // Iterate through the list of albums
                        for (albumItem in albumList) {
                            // Extract the title and append it to the StringBuilder
                            albumTitles.append("${albumItem.title}\n\n")
                        }
                        // Update the TextView with all album titles
                        binding.titleTextView.text = albumTitles.toString()
                    } else {
                        binding.titleTextView.text = "No albums found."
                    }
                } else {
                    // Handle unsuccessful response (e.g., HTTP error codes)
                    binding.titleTextView.text = "Error: ${response.code()} ${response.message()}"
                }
            })
        }
    }
    ```

    *   `binding: ActivityMainBinding`: Initializes View Binding for easier access to UI elements.
    *   `RetrofitInstance.albumService`: Gets the pre-configured `AlbumService` instance.
    *   `liveData(Dispatchers.IO) { ... }`: This is a Kotlin Coroutine builder that creates a LiveData. The `Dispatchers.IO` specifies that the network operation (`albumService.getAlbums()`) should happen on an I/O optimized background thread, preventing UI freezes. `emit(response)` sends the result to any observers.
    *   `responseLiveData.observe(this, Observer { ... })`: This line sets up an observer on the `responseLiveData`. When data is emitted (i.e., the network request completes), the lambda block executes on the main thread.
    *   `response.isSuccessful`: Checks if the HTTP response indicates success (e.g., 200 OK).
    *   `response.body()`: Retrieves the deserialized data (our `Albums` object).
    *   The `StringBuilder` efficiently appends all album titles, and then the `TextView` is updated. `append()` is generally preferred over directly setting `text` in a loop for performance in web services scenarios, though for small lists it might not matter much.

Now, run your app on an emulator or a physical device. If everything is set up correctly, you should see a long list of album titles displayed on your screen, fetched from the internet!

## Conclusion

You've now successfully implemented Retrofit to perform network requests in your Android application. The key steps involve:

1.  Adding necessary Retrofit and Gson dependencies.
2.  Declaring internet permissions in the manifest.
3.  Creating Data Classes (POJOs) to model your JSON response.
4.  Defining an API service interface with HTTP annotations.
5.  Setting up a singleton Retrofit instance.
6.  Fetching and observing data, typically using LiveData and Coroutines, to update your UI.

This foundational understanding of Retrofit, APIs, REST, and JSON is crucial for building modern Android applications that interact with external services. While this example provides a clear understanding of the core mechanics, future projects will delve into more professional implementations, including error handling, advanced request types, and architectural patterns.