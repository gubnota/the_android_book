# Notes App (MVVM + ROOM Database) in Android Studio using Kotlin ｜ Part 2： Setup Room Database

Welcome back to the second part of our Notes App series. In the [previous video/chapter], we covered the foundational prerequisites, including setting up Gradle dependencies and plugins, designing the XML layouts, configuring the navigation graph, and organizing resources like icons, colors, and themes into appropriate packages. If you haven't watched/read that yet, it's highly recommended to do so before proceeding, as it lays the groundwork for what we're about to build.

In this chapter, we will dive deep into setting up the Room Database for our Notes App. We'll explore its core components and implement them step-by-step to enable persistent data storage.

## Understanding Room Database Components

Before we begin coding, let's briefly recap the fundamental components of the Room Persistence Library:

*   **Entity:** An `Entity` represents a table within the Room database. Each instance of an entity class corresponds to a row in the database table, and its fields represent the columns.
*   **DAO (Data Access Object):** The `DAO` is an interface or abstract class that defines the methods for interacting with the database. It provides the necessary queries (insert, update, delete, select, etc.) without exposing the underlying database structure.
*   **Database:** The `Database` class is an abstract class that extends `RoomDatabase`. It serves as the main access point for the underlying connection to your app's relational data. It holds the database instance and provides access to the DAOs.

We will now proceed to create classes for each of these components.

## Implementing the Room Database

### 1. Creating the Entity Class (`Node`)

First, let's define our `Node` entity, which will represent the "notes" in our application. This class will define the structure of our notes table in the database.

Under your `model` package, create a new data class named `Node`.

**Key Annotations and Properties:**

*   **`@Entity(tableName = "nodes")`**: This annotation marks the class as a Room entity and specifies the name of the database table it corresponds to.
*   **`@PrimaryKey(autoGenerate = true)`**: This annotation designates the `id` field as the primary key for the table. `autoGenerate = true` means Room will automatically assign a unique ID to each new note.
*   **`nodeTitle: String` and `nodeDescription: String`**: These fields will serve as columns in our `nodes` table, storing the title and description of each note.
*   **`@Parcelize` and `Parcelable`**: To facilitate the transfer of `Node` objects between different components like Activities or Fragments (e.g., when navigating to an edit screen), we implement the `Parcelable` interface and use the `@Parcelize` annotation. `Parcelize` is a Kotlin Android Extensions plugin that automatically generates `Parcelable` boilerplate code, converting complex data objects into a simple format for efficient data transfer.

Here's how your `Node` data class should look:

```kotlin
import android.os.Parcelable
import androidx.room.Entity
import androidx.room.PrimaryKey
import kotlinx.parcelize.Parcelize

@Entity(tableName = "nodes")
@Parcelize
data class Node(
    @PrimaryKey(autoGenerate = true)
    val id: Int = 0, // Default value for auto-generation
    val nodeTitle: String,
    val nodeDescription: String
) : Parcelable
```

### 2. Creating the DAO Interface (`NodeDAO`)

Next, we'll create our Data Access Object (DAO) interface. This interface will define the methods for performing CRUD (Create, Read, Update, Delete) operations on our `Node` entity.

Under your `database` package, create a new interface named `NodeDAO`.

**Key Annotations and Methods:**

*   **`@Dao`**: This annotation marks the interface as a Data Access Object.
*   **Insert Query (`insertNode`)**:
    *   **`@Insert(onConflict = OnConflictStrategy.REPLACE)`**: This annotation defines an insert operation. `OnConflictStrategy.REPLACE` specifies that if a new note with the same primary key (ID) as an existing note is inserted, the old note will be replaced by the new one. This ensures data integrity and prevents conflicts.
    *   **`suspend fun insertNode(node: Node)`**: The `suspend` keyword indicates that this function is a suspend function and must be called from a coroutine. This ensures that database operations are performed off the main UI thread to prevent ANRs (Application Not Responding) errors.
*   **Update Query (`updateNode`)**:
    *   **`@Update`**: This annotation defines an update operation.
    *   **`suspend fun updateNode(node: Node)`**: Similar to insert, this is a suspend function to update an existing node.
*   **Delete Query (`deleteNode`)**:
    *   **`@Delete`**: This annotation defines a delete operation.
    *   **`suspend fun deleteNode(node: Node)`**: A suspend function to delete a specific node.
*   **Read All Nodes Query (`getAllNodes`)**:
    *   **`@Query("SELECT * FROM nodes ORDER BY id DESC")`**: This annotation allows us to write custom SQL queries.
        *   `SELECT * FROM nodes`: Selects all columns from the `nodes` table.
        *   `ORDER BY id DESC`: Orders the results by `id` in descending order, ensuring that the most recently added notes appear at the top.
    *   **`fun getAllNodes(): LiveData<List<Node>>`**: This function returns a `LiveData` object containing a list of `Node` entities. `LiveData` is an observable data holder class that is lifecycle-aware, meaning it only updates when the observed component is in an active lifecycle state.
*   **Search Nodes Query (`searchNode`)**:
    *   **`@Query("SELECT * FROM nodes WHERE nodeTitle LIKE :query OR nodeDescription LIKE :query")`**: This custom query allows searching for notes based on keywords.
        *   `LIKE :query`: This is a pattern matching operator. `:query` is a placeholder for the search string. The system will automatically handle the wildcard characters (e.g., `%query%`) for efficient searching.
        *   `OR nodeDescription LIKE :query`: The search will match if the keyword is found in either the `nodeTitle` or the `nodeDescription`.
    *   **`fun searchNode(query: String): LiveData<List<Node>>`**: Returns `LiveData` with a list of matching `Node` entities. The `query` parameter can be `null` if no specific search criteria are provided.

Here's the `NodeDAO` interface:

```kotlin
import androidx.lifecycle.LiveData
import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update

@Dao
interface NodeDAO {

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertNode(node: Node)

    @Update
    suspend fun updateNode(node: Node)

    @Delete
    suspend fun deleteNode(node: Node)

    @Query("SELECT * FROM nodes ORDER BY id DESC")
    fun getAllNodes(): LiveData<List<Node>>

    @Query("SELECT * FROM nodes WHERE nodeTitle LIKE :query OR nodeDescription LIKE :query")
    fun searchNode(query: String): LiveData<List<Node>>
}
```

### 3. Creating the Database Class (`NodeDatabase`)

Finally, we'll set up the main Room database class. This abstract class will link our `Node` entity and `NodeDAO` interface together.

Under your `database` package, create a new abstract class named `NodeDatabase`.

**Key Annotations and Concepts:**

*   **`@Database(entities = [Node::class], version = 1)`**:
    *   `entities = [Node::class]`: Declares the list of entities (tables) that belong to this database. Here, we only have our `Node` entity.
    *   `version = 1`: Specifies the version of the database. When you make schema changes (e.g., add a new column or table), you need to increment this version.
*   **`abstract class NodeDatabase : RoomDatabase()`**:
    *   The class must be `abstract` because Room generates the implementation at compile time.
    *   It must extend `RoomDatabase`.
*   **`abstract fun getNoteDao(): NodeDAO`**: This abstract function provides access to the `NodeDAO` interface, allowing us to perform database operations. Room will generate the body for this function.
*   **`companion object` (Singleton Pattern)**:
    *   The `companion object` block is used to implement the Singleton pattern, ensuring that only one instance of the `NodeDatabase` is created throughout the application's lifecycle. This is crucial for performance and preventing resource leaks.
    *   **`@Volatile var instance: NodeDatabase? = null`**:
        *   `@Volatile`: This annotation ensures that changes made by one thread to the `instance` variable are immediately visible to all other threads. This is important in multi-threaded environments to maintain data consistency.
        *   `instance`: Holds the single instance of `NodeDatabase` or `null` if not yet created.
    *   **`private val LOCK = Any()`**: A simple object used as a lock to synchronize the database creation process, preventing multiple threads from creating the database simultaneously.
    *   **`operator fun invoke(context: Context) = instance ?: synchronized(LOCK) { ... }`**:
        *   This is a custom `invoke` operator function for the companion object. It allows you to create an instance of `NodeDatabase` simply by calling `NodeDatabase(context)`.
        *   **`instance ?: ...`**: This uses the Elvis operator (`?:`). If `instance` is already initialized (not null), it returns the existing instance.
        *   **`synchronized(LOCK) { ... }`**: This block ensures that only one thread can execute the code inside it at a time. This is the core of the double-check locking pattern for thread-safe singleton creation.
        *   **`instance ?: createDatabase(context).also { instance = it }`**: Inside the synchronized block, it checks `instance` again (double-check locking). If still null, it calls `createDatabase` to build the database and assigns the result to `instance`, then returns it.
    *   **`private fun createDatabase(context: Context) = Room.databaseBuilder(...)`**:
        *   **`Room.databaseBuilder(context.applicationContext, NodeDatabase::class.java, "node_db")`**: This method creates the database instance.
            *   `context.applicationContext`: Provides the application context.
            *   `NodeDatabase::class.java`: Specifies the database class.
            *   `"node_db"`: Defines the name of the database file.
        *   **`.build()`**: Finalizes the database builder.

Here's the `NodeDatabase` abstract class:

```kotlin
import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase

@Database(entities = [Node::class], version = 1)
abstract class NodeDatabase : RoomDatabase() {

    abstract fun getNoteDao(): NodeDAO

    companion object {
        @Volatile
        private var instance: NodeDatabase? = null
        private val LOCK = Any()

        operator fun invoke(context: Context) = instance ?: synchronized(LOCK) {
            instance ?: createDatabase(context).also { instance = it }
        }

        private fun createDatabase(context: Context) =
            Room.databaseBuilder(
                context.applicationContext,
                NodeDatabase::class.java,
                "node_db"
            ).build()
    }
}
```

## Setting Up the Repository (`NodeRepository`)

The Repository layer acts as an abstraction between the ViewModel and the data sources (in our case, the Room database). It's responsible for managing data operations and providing a clean API to the rest of the application.

Under your `repository` package, create a new class named `NodeRepository`.

**Key Components and Functions:**

*   **Constructor Injection**: The `NodeRepository` class will receive an instance of `NodeDatabase` through its constructor.
*   **DAO Access**: It will use the `NodeDAO` provided by the database instance to perform actual database operations.
*   **Wrapper Functions**: It provides wrapper functions for each database operation (insert, delete, update, get all, search), simply delegating the calls to the `NodeDAO`. This abstraction makes your data layer more modular and testable.

```kotlin
import androidx.lifecycle.LiveData

class NodeRepository(private val db: NodeDatabase) {

    // Function to insert a node
    suspend fun insertNode(node: Node) = db.getNoteDao().insertNode(node)

    // Function to delete a node
    suspend fun deleteNode(node: Node) = db.getNoteDao().deleteNode(node)

    // Function to update a node
    suspend fun updateNode(node: Node) = db.getNoteDao().updateNode(node)

    // Function to get all nodes
    fun getAllNodes(): LiveData<List<Node>> = db.getNoteDao().getAllNodes()

    // Function to search for nodes
    fun searchNode(query: String): LiveData<List<Node>> = db.getNoteDao().searchNode(query)
}
```

With the `NodeRepository` in place, our Room database setup is complete. We now have a robust and well-structured data layer capable of handling notes. In the next part, we will integrate this data layer with the MVVM architecture, specifically by implementing the ViewModel and connecting it to our UI.