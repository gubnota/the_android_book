# News App in Android Studio using Kotlin ｜ Part 3 - Setup ROOM Database

Welcome back! In this part of our news app development series, we will focus entirely on integrating and configuring the ROOM database. This is a crucial step as it enables us to persist user-favorite news articles within the application.

## Why ROOM Database?

The primary reason for incorporating a ROOM database is to save favorite news articles. When a user marks an article as a favorite, we need to store it locally so that it remains available even after the app is closed and reopened. This ensures a persistent and seamless user experience for the "Favorite" tab.

Before diving into the implementation, let's briefly recall the three core components of any ROOM database:
*   **Entity**: Defines the structure of a database table.
*   **Data Access Object (DAO)**: Provides methods for interacting with the database (e.g., insert, query, delete).
*   **Database**: Serves as the main access point for the entire database, orchestrating entities and DAOs.

We will create classes for each of these components.

## 1. Creating the Entity

An entity in ROOM represents a database table. It defines the table's columns, their data types, and the primary key. Fortunately, we already have an `Article` data class, which mirrors the structure of our JSON news data. We will simply adapt this existing class to serve as our entity.

To convert the `Article` data class into a ROOM entity:

1.  **Add `@Entity` Annotation**: Above the `Article` data class, add the `@Entity` annotation and specify the `tableName`.
    ```kotlin
    @Entity(tableName = "articles")
    data class Article(...) {
        // ...
    }
    ```
2.  **Define Primary Key**: A primary key is essential for uniquely identifying each row in the table. We'll add a new `id` field and designate it as the primary key.
    ```kotlin
    @Entity(tableName = "articles")
    data class Article(
        @PrimaryKey(autoGenerate = true)
        val id: Int? = null, // ID can be null initially, database auto-generates it
        // ... existing fields like author, content, description, etc.
    ) {
        // ...
    }
    ```
    *   `@PrimaryKey`: Marks `id` as the primary key.
    *   `autoGenerate = true`: Instructs the database to automatically generate a unique value for `id` when a new article is inserted.
    *   `id: Int? = null`: Allows the `id` to be null initially, as it will be populated by the database upon insertion.

With these changes, our `Article` data class is now ready to be used as a database table.

## 2. Creating the Data Access Object (DAO)

The DAO is an interface that declares abstract methods for performing CRUD (Create, Read, Update, Delete) operations on our database entities.

To create the `ArticleDao` interface:

1.  **Create `ArticleDao` Interface**: Right-click on your `db` package (or appropriate package) and create a new Interface named `ArticleDao`.
2.  **Add `@Dao` Annotation**: Mark the interface with the `@Dao` annotation.
    ```kotlin
    @Dao
    interface ArticleDao {
        // CRUD operations will be defined here
    }
    ```
3.  **Implement CRUD Operations**: We need three main operations for our favorite articles:
    *   **Insert/Update (`upsert`)**: To add a new article or update an existing one.
        ```kotlin
        @Insert(onConflict = OnConflictStrategy.REPLACE)
        suspend fun upsert(article: Article): Long
        ```
        *   `@Insert`: Annotation for insert operations.
        *   `onConflict = OnConflictStrategy.REPLACE`: If an article with the same primary key already exists, the old data will be replaced with the new data. This is a safe way to handle potential conflicts.
        *   `suspend fun upsert(...)`: This is a suspend function, meaning it should be called from a coroutine. Database operations are often long-running and should be performed on a background thread.
        *   `returns Long`: Typically returns the row ID of the inserted item or the updated item.

    *   **Query All (`getAllArticles`)**: To retrieve all favorite articles.
        ```kotlin
        @Query("SELECT * FROM articles")
        fun getAllArticles(): LiveData<List<Article>>
        ```
        *   `@Query("SELECT * FROM articles")`: Defines a SQL query to select all columns (`*`) from the `articles` table.
        *   `fun getAllArticles()`: The function name.
        *   `LiveData<List<Article>>`: The return type. `LiveData` is an observable data holder, meaning our UI components can observe changes in the list of articles and automatically update. This function does not need to be `suspend` because `LiveData` already handles background threading for data observation.

    *   **Delete (`deleteArticle`)**: To remove a favorite article.
        ```kotlin
        @Delete
        suspend fun deleteArticle(article: Article)
        ```
        *   `@Delete`: Annotation for delete operations.
        *   `suspend fun deleteArticle(...)`: Another suspend function to ensure deletion happens on a background thread.

Our `ArticleDao` interface is now complete, providing all necessary methods for interacting with our `articles` table.

## 3. Understanding Type Converters

ROOM database inherently supports primitive data types like `Int`, `String`, `Long`, etc. However, our `Article` data class contains a `Source` object, which is a complex data type. The database cannot directly store objects. This is where **Type Converters** come into play.

Type Converters are used to transform complex data types (unsupported by the database) into a format that the database can understand (e.g., a `String`) and vice-versa.

To implement Type Converters:

1.  **Make `Article` Serializable**: To facilitate the conversion of the `Source` object, we will mark our `Article` class as `Serializable`. This is not strictly required by Room's TypeConverters, but useful if you plan to pass Article objects between components (e.g., using Bundles in Android).
    ```kotlin
    @Entity(tableName = "articles")
    @Serializable // Add this annotation
    data class Article(...) {
        // ...
    }
    ```
2.  **Create `Converters` Class**: Right-click on the `db` package and create a new class named `Converters`.
3.  **Add `@TypeConverter` Annotation to Functions**: Inside `Converters`, we'll create two functions: one to convert `Source` to `String` and another to convert `String` back to `Source`. Each function needs the `@TypeConverter` annotation.

    ```kotlin
    class Converters {
        @TypeConverter
        fun fromSource(source: Source): String {
            // We only need the name from the Source object for storage
            return source.name
        }

        @TypeConverter
        fun toSource(name: String): Source {
            // When retrieving, create a new Source object using the name
            // ID is not relevant for our purposes, so we can pass any value or null for it
            return Source(name, name) // Assuming Source has (id: String?, name: String) constructor
        }
    }
    ```
    *   `fromSource(source: Source): String`: This function converts a `Source` object into its `name` (a `String`). This is what will be stored in the database.
    *   `toSource(name: String): Source`: This function takes the `name` `String` from the database and converts it back into a `Source` object. Since our `Source` data class has both `id` and `name`, and we only store the `name`, we can use `name` for both parameters when reconstructing the `Source` object.

Now that our Type Converters are defined, the database will know how to handle the `Source` object within our `Article` entity.

## 4. Setting up the Room Database

The final component is the `RoomDatabase` class itself. This abstract class serves as the main entry point for interacting with our database. It defines the database version, lists the entities, and registers the type converters.

To set up the `ArticleDatabase` class:

1.  **Create `ArticleDatabase` Class**: Right-click on the `db` package and create a new Abstract Class named `ArticleDatabase`.
2.  **Add `@Database` and `@TypeConverters` Annotations**:
    ```kotlin
    @Database(
        entities = [Article::class], // List all entities here
        version = 1 // Database version
    )
    @TypeConverters(Converters::class) // Register our Type Converters
    abstract class ArticleDatabase : RoomDatabase() {
        // ...
    }
    ```
    *   `@Database`: Marks this class as a ROOM database.
        *   `entities = [Article::class]`: Specifies the entities that belong to this database.
        *   `version = 1`: Sets the database version. Increment this when you make schema changes (e.g., add a new column).
    *   `@TypeConverters(Converters::class)`: Registers our `Converters` class with the database, allowing ROOM to use them for unsupported data types.
    *   `abstract class ArticleDatabase : RoomDatabase()`: The class must be abstract and extend `RoomDatabase`.

3.  **Define Abstract DAO Function**: Inside the `ArticleDatabase` class, declare an abstract function that returns our `ArticleDao`.
    ```kotlin
    abstract class ArticleDatabase : RoomDatabase() {
        abstract fun getArticleDao(): ArticleDao
    }
    ```
    *   `abstract fun getArticleDao(): ArticleDao`: This abstract function will be implemented by ROOM automatically, providing access to our DAO methods.

4.  **Implement Singleton Pattern with Companion Object**: To ensure that only one instance of the database is created (a singleton), we use a `companion object`. This is crucial for performance and resource management.

    ```kotlin
    abstract class ArticleDatabase : RoomDatabase() {
        abstract fun getArticleDao(): ArticleDao

        companion object {
            @Volatile
            private var INSTANCE: ArticleDatabase? = null
            private val LOCK = Any()

            operator fun invoke(context: Context) = INSTANCE ?: synchronized(LOCK) {
                INSTANCE ?: createDatabase(context).also { INSTANCE = it }
            }

            private fun createDatabase(context: Context) =
                Room.databaseBuilder(
                    context.applicationContext,
                    ArticleDatabase::class.java,
                    "article_db.db" // Database file name
                ).build()
        }
    }
    ```
    *   `companion object`: Contains static members that can be accessed directly via the class name (e.g., `ArticleDatabase.invoke(context)`).
    *   `@Volatile private var INSTANCE: ArticleDatabase? = null`:
        *   `@Volatile`: Ensures that changes made by one thread to `INSTANCE` are immediately visible to all other threads.
        *   `INSTANCE`: Holds the single instance of our database, initialized to `null`.
    *   `private val LOCK = Any()`: A dummy object used for synchronization to prevent multiple threads from creating the database simultaneously.
    *   `operator fun invoke(context: Context) = INSTANCE ?: synchronized(LOCK) { ... }`:
        *   `operator fun invoke`: Allows us to call `ArticleDatabase(context)` directly, like a constructor, to get the database instance.
        *   `INSTANCE ?: ...`: Checks if `INSTANCE` is already initialized. If yes, it returns it immediately.
        *   `synchronized(LOCK) { ... }`: If `INSTANCE` is null, it enters a synchronized block. This ensures that only one thread can execute the code inside the block at a time, preventing race conditions during database creation.
        *   `INSTANCE ?: createDatabase(context).also { INSTANCE = it }`: Inside the synchronized block, it checks `INSTANCE` again (double-check locking). If still null, it calls `createDatabase` to build the database and then assigns the result to `INSTANCE`. `also` is a Kotlin scope function that executes the given block and returns the original object.
    *   `private fun createDatabase(context: Context) = Room.databaseBuilder(...)`:
        *   `Room.databaseBuilder`: The core method for creating a ROOM database instance.
            *   `context.applicationContext`: Provides the application context.
            *   `ArticleDatabase::class.java`: The database class.
            *   `"article_db.db"`: The name of the database file on the device.
        *   `.build()`: Finalizes the database creation.

With this setup, our ROOM database is fully configured and ready to be used for storing and retrieving favorite news articles.

## What's Next?

In the next part of this series, we will integrate our ROOM database with the UI by setting up the adapter to display and manage favorite articles. Stay tuned!