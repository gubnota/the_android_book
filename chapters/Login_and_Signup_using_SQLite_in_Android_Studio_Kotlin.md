# Login and Signup using SQLite in Android Studio ｜ Kotlin

This chapter will guide you through building a fundamental login and signup system within an Android application using SQLite, a lightweight local database, and Kotlin. While the concepts can initially appear intricate due to dealing with database queries, we will simplify them into manageable steps. SQLite is a versatile tool capable of storing various types of local data, not just user credentials.

## Project Setup and Prerequisites

Before diving into the core logic, let's set up our Android Studio project and configure the necessary prerequisites.

### Creating the Android Project

1.  Open Android Studio.
2.  Create a new project.
3.  Select "Empty Views Activity" as your template.
4.  Click "Next".
5.  Name your project `LoginSignupSQL`.
6.  Ensure the language is set to Kotlin.
7.  Click "Finish".

### Initial Prerequisites

We need to make a few adjustments to our project files for a consistent look and feel, and to enable modern Android development features.

#### `colors.xml` Modification

1.  Navigate to `res/values/colors.xml`.
2.  Duplicate an existing color line (e.g., `ctrl+d` on Windows/Linux or `cmd+d` on Mac).
3.  Rename the new color to `green`.
4.  Set its hex code to `#4fa853`.

    ```xml
    <!-- res/values/colors.xml -->
    <resources>
        <!-- ... existing colors ... -->
        <color name="green">#4fa853</color>
    </resources>
    ```

#### `themes.xml` Modification

1.  Navigate to `res/values/themes.xml`.
2.  Locate the `item` tag for `colorPrimary`.
3.  Uncomment this line if it's commented out and set its `name` to `green`.
4.  Duplicate this line (`ctrl+d`/`cmd+d`).
5.  Change the duplicated `item`'s `name` to `colorPrimaryVariant`.
6.  Duplicate again.
7.  Change the new `item`'s `name` to `android:statusBarColor`.

    ```xml
    <!-- res/values/themes.xml -->
    <resources xmlns:tools="http://schemas.android.com/tools">
        <!-- Base application theme. -->
        <style name="Theme.LoginSignupSQL" parent="Theme.MaterialComponents.DayNight.DarkActionBar">
            <!-- Primary brand color. -->
            <item name="colorPrimary">@color/green</item>
            <item name="colorPrimaryVariant">@color/green</item>
            <item name="colorOnPrimary">@color/white</item>
            <!-- Secondary brand color. -->
            <item name="colorSecondary">@color/teal_200</item>
            <item name="colorSecondaryVariant">@color/teal_700</item>
            <item name="colorOnSecondary">@color/black</item>
            <!-- Status bar color. -->
            <item name="android:statusBarColor" tools:targetApi="l">?attr/colorPrimaryVariant</item>
            <!-- Customize your theme here. -->
        </style>
    </resources>
    ```

#### Enabling View Binding in `build.gradle`

View Binding is a feature that allows you to more easily write code that interacts with views.

1.  Open your module-level `build.gradle` file (usually `app/build.gradle`).
2.  Inside the `android { ... }` block, add the `buildFeatures` block and enable `viewBinding`.
3.  Click "Sync Now" when prompted.

    ```gradle
    // app/build.gradle
    android {
        // ... existing configurations ...

        buildFeatures {
            viewBinding true
        }
    }
    ```

#### Creating a Custom EditText Border Drawable

To make our input fields visually appealing, we'll define a custom border.

1.  Right-click on the `drawable` folder (`res/drawable`).
2.  Select `New` -> `Drawable Resource File`.
3.  Name it `edit_text_border`.
4.  Change the root element (`selector`) to `shape` and click "OK".
5.  Modify `edit_text_border.xml` to define a rectangle shape with a green stroke and rounded corners.

    ```xml
    <!-- res/drawable/edit_text_border.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
        android:shape="rectangle">
        <stroke
            android:width="2dp"
            android:color="@color/green" />
        <corners
            android:radius="20dp" />
    </shape>
    ```

#### Creating Login and Signup Activities

We need separate activities for the login and signup processes.

1.  Right-click on your app's package (e.g., `com.example.loginsignupsql`).
2.  Select `New` -> `Activity` -> `Empty Views Activity`.
3.  Name the first activity `LoginActivity`.
4.  **Important:** Ensure "Launcher Activity" is **unchecked** for this and subsequent new activities.
5.  Click "Finish".
6.  Repeat the steps for a second activity, naming it `SignupActivity`.

#### Configuring the `AndroidManifest.xml`

By default, `MainActivity` is designated as the launcher activity. We want `LoginActivity` to be our initial screen.

1.  Open `AndroidManifest.xml`.
2.  Locate the `intent-filter` block within the `MainActivity` declaration.
3.  Cut (Ctrl+X/Cmd+X) this `intent-filter` block.
4.  Paste it inside the `LoginActivity` declaration.
5.  Change `android:exported="true"` to `android:exported="false"` for `MainActivity` (if not already `false`). This prevents `MainActivity` from being launched directly by other apps or components.

    ```xml
    <!-- AndroidManifest.xml -->
    <manifest xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools">

        <application
            android:allowBackup="true"
            android:dataExtractionRules="@xml/data_extraction_rules"
            android:fullBackupContent="@xml/backup_rules"
            android:icon="@mipmap/ic_launcher"
            android:label="@string/app_name"
            android:roundIcon="@mipmap/ic_launcher_round"
            android:supportsRtl="true"
            android:theme="@style/Theme.LoginSignupSQL"
            tools:targetApi="31">

            <!-- LoginActivity will be the launcher -->
            <activity
                android:name=".LoginActivity"
                android:exported="true">
                <intent-filter>
                    <action android:name="android.intent.action.MAIN" />
                    <category android:name="android.intent.category.LAUNCHER" />
                </intent-filter>
            </activity>

            <!-- MainActivity is no longer the launcher -->
            <activity
                android:name=".MainActivity"
                android:exported="false" />

            <!-- SignupActivity is not a launcher -->
            <activity
                android:name=".SignupActivity"
                android:exported="false" />

        </application>
    </manifest>
    ```

With all prerequisites configured, close any open tabs to maintain a clean workspace.

## Designing the User Interface

Now, let's design the layouts for our signup, login, and main activities. We'll use `ConstraintLayout` for flexible positioning.

### `activity_signup.xml`

The signup screen will include fields for username and password, a signup button, and a text view to redirect to the login screen.

```xml
<!-- res/layout/activity_signup.xml -->
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/signup_background"
    tools:context=".SignupActivity">

    <!-- Title/Header -->
    <TextView
        android:id="@+id/signup_title"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Sign Up"
        android:textSize="34sp"
        android:textStyle="bold"
        android:textColor="@color/white"
        app:layout_constraintBottom_toTopOf="@+id/signup_username"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintVertical_chainStyle="packed"
        android:layout_marginBottom="32dp"/>

    <!-- Username Input -->
    <EditText
        android:id="@+id/signup_username"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginStart="32dp"
        android:layout_marginEnd="32dp"
        android:hint="Username"
        android:padding="12dp"
        android:background="@drawable/edit_text_border"
        android:inputType="textPersonName"
        android:textColor="@color/black"
        android:textColorHint="@android:color/darker_gray"
        app:layout_constraintBottom_toTopOf="@+id/signup_password"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_title"
        android:layout_marginBottom="16dp"/>

    <!-- Password Input -->
    <EditText
        android:id="@+id/signup_password"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginStart="32dp"
        android:layout_marginEnd="32dp"
        android:hint="Password"
        android:padding="12dp"
        android:background="@drawable/edit_text_border"
        android:inputType="textPassword"
        android:textColor="@color/black"
        android:textColorHint="@android:color/darker_gray"
        app:layout_constraintBottom_toTopOf="@+id/signup_button"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_username"
        android:layout_marginBottom="24dp"/>

    <!-- Signup Button -->
    <Button
        android:id="@+id/signup_button"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Sign Up"
        android:backgroundTint="@color/green"
        android:textColor="@color/white"
        android:paddingLeft="40dp"
        android:paddingRight="40dp"
        android:paddingTop="12dp"
        android:paddingBottom="12dp"
        android:textSize="18sp"
        app:cornerRadius="20dp"
        app:layout_constraintBottom_toTopOf="@+id/login_redirect"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_password"
        android:layout_marginBottom="16dp"/>

    <!-- Redirect to Login -->
    <TextView
        android:id="@+id/login_redirect"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Already registered? Login"
        android:textColor="@color/white"
        android:textSize="16sp"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_button"
        android:layout_marginBottom="32dp"/>

</androidx.constraintlayout.widget.ConstraintLayout>
```

**Note:** The `android:background="@drawable/signup_background"` refers to a custom drawable not provided in the transcript. For this example, you might create a simple color or gradient drawable named `signup_background.xml` in your `drawable` folder for demonstration, or use a solid color directly.

### `activity_login.xml`

The login screen will be very similar to the signup screen, reusing much of the layout structure with minor text and ID changes.

1.  Copy the entire content of `activity_signup.xml`.
2.  Paste it into `activity_login.xml`.
3.  Make the following changes:
    *   Change `tools:context=".SignupActivity"` to `tools:context=".LoginActivity"`.
    *   Change the `signup_title` text to "Login".
    *   Change `android:background` to `login_background` (similar to signup, you might need to create this drawable).
    *   Change the `id` of the username `EditText` from `signup_username` to `login_username`.
    *   Change the `id` of the password `EditText` from `signup_password` to `login_password`.
    *   Change the `id` of the button from `signup_button` to `login_button`, and its `android:text` to "Login".
    *   Change the `id` of the `TextView` from `login_redirect` to `signup_redirect`, and its `android:text` to "Not yet registered? Signup".
    *   **Crucially, update all `app:layout_constraint...` attributes** to refer to the new IDs (e.g., `app:layout_constraintTop_toBottomOf="@+id/login_username"` instead of `signup_username`).

    ```xml
    <!-- res/layout/activity_login.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="@drawable/login_background"
        tools:context=".LoginActivity">

        <!-- Title/Header -->
        <TextView
            android:id="@+id/login_title"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Login"
            android:textSize="34sp"
            android:textStyle="bold"
            android:textColor="@color/white"
            app:layout_constraintBottom_toTopOf="@+id/login_username"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toTopOf="parent"
            app:layout_constraintVertical_chainStyle="packed"
            android:layout_marginBottom="32dp"/>

        <!-- Username Input -->
        <EditText
            android:id="@+id/login_username"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="32dp"
            android:layout_marginEnd="32dp"
            android:hint="Username"
            android:padding="12dp"
            android:background="@drawable/edit_text_border"
            android:inputType="textPersonName"
            android:textColor="@color/black"
            android:textColorHint="@android:color/darker_gray"
            app:layout_constraintBottom_toTopOf="@+id/login_password"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@+id/login_title"
            android:layout_marginBottom="16dp"/>

        <!-- Password Input -->
        <EditText
            android:id="@+id/login_password"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="32dp"
            android:layout_marginEnd="32dp"
            android:hint="Password"
            android:padding="12dp"
            android:background="@drawable/edit_text_border"
            android:inputType="textPassword"
            android:textColor="@color/black"
            android:textColorHint="@android:color/darker_gray"
            app:layout_constraintBottom_toTopOf="@+id/login_button"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@+id/login_username"
            android:layout_marginBottom="24dp"/>

        <!-- Login Button -->
        <Button
            android:id="@+id/login_button"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Login"
            android:backgroundTint="@color/green"
            android:textColor="@color/white"
            android:paddingLeft="40dp"
            android:paddingRight="40dp"
            android:paddingTop="12dp"
            android:paddingBottom="12dp"
            android:textSize="18sp"
            app:cornerRadius="20dp"
            app:layout_constraintBottom_toTopOf="@+id/signup_redirect"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@+id/login_password"
            android:layout_marginBottom="16dp"/>

        <!-- Redirect to Signup -->
        <TextView
            android:id="@+id/signup_redirect"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Not yet registered? Signup"
            android:textColor="@color/white"
            android:textSize="16sp"
            app:layout_constraintBottom_toBottomOf="parent"
            app:layout_constraintEnd_toEndOf="parent"
            app:layout_constraintStart_toStartOf="parent"
            app:layout_constraintTop_toBottomOf="@+id/login_button"
            android:layout_marginBottom="32dp"/>

    </androidx.constraintlayout.widget.ConstraintLayout>
    ```

### `activity_main.xml`

This is the screen the user will land on after a successful login. For simplicity, we'll just add a welcoming `TextView`.

```xml
<!-- res/layout/activity_main.xml -->
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Welcome! You are logged in."
        android:textSize="24sp"
        android:textColor="@color/black"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
```

With the UI designs complete, let's move on to the core logic.

## Implementing SQLite Logic with `DatabaseHelper`

SQLite operations involve queries – instructions to insert, delete, read, or update data. We will encapsulate all our SQLite interactions within a dedicated `DatabaseHelper` class.

### The `DatabaseHelper` Class

Create a new Kotlin class named `DatabaseHelper` in your app's package.

1.  Right-click on your package (e.g., `com.example.loginsignupsql`).
2.  Select `New` -> `Kotlin Class/File`.
3.  Name it `DatabaseHelper`.
4.  Select `Class`.

This class will manage our database creation, versioning, and CRUD (Create, Read, Update, Delete) operations. We'll break down its implementation into six key steps.

#### Step 1: Declare Constants

Inside the `DatabaseHelper` class, we'll define a `companion object` to hold our constant values. A `companion object` in Kotlin allows you to define a singleton object within a class, meaning there will only ever be one instance of it. This instance can be accessed directly using the class name, similar to static members in Java.

```kotlin
// DatabaseHelper.kt
package com.example.loginsignupsql

import android.content.ContentValues
import android.content.Context
import android.database.Cursor
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

class DatabaseHelper(context: Context) : SQLiteOpenHelper(
    context, DATABASE_NAME, null, DATABASE_VERSION
) {

    companion object {
        private const val DATABASE_NAME = "UserDatabase"
        private const val DATABASE_VERSION = 1
        private const val TABLE_NAME = "data" // Renamed from 'table_name' in transcript for clarity
        private const val COLUMN_ID = "id"
        private const val COLUMN_USERNAME = "username"
        private const val COLUMN_PASSWORD = "password"
    }

    // ... rest of the class implementation will go here
}
```

#### Step 2: Extend `SQLiteOpenHelper`

Our `DatabaseHelper` class must inherit from `SQLiteOpenHelper`. The constructor of `SQLiteOpenHelper` is responsible for managing database creation and versioning.

```kotlin
// DatabaseHelper.kt (continued)
// ... (companion object from Step 1) ...

class DatabaseHelper(context: Context) : SQLiteOpenHelper(
    context, DATABASE_NAME, null, DATABASE_VERSION
) {
    // ... (companion object) ...

    // onCreate and onUpgrade methods will be implemented here
    override fun onCreate(db: SQLiteDatabase?) {
        // Step 3: Create Table
    }

    override fun onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int) {
        // Step 4: Drop Table
    }

    // ... (insertUser and readUser functions will be added later) ...
}
```

#### Step 3: `onCreate` - Create Table

The `onCreate` method is called when the database is created for the first time. Here, we define the SQL query to create our user table.

```kotlin
// DatabaseHelper.kt (continued)
// ... (class definition and companion object) ...

    override fun onCreate(db: SQLiteDatabase?) {
        val createTableQuery = """
            CREATE TABLE $TABLE_NAME (
                $COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                $COLUMN_USERNAME TEXT,
                $COLUMN_PASSWORD TEXT
            )
        """.trimIndent()
        db?.execSQL(createTableQuery)
    }

    // ... (onUpgrade and other functions) ...
```

*   `CREATE TABLE`: SQL command to create a new table.
*   `$TABLE_NAME`: The name of our table, obtained from constants.
*   `$COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT`: Defines an `id` column as an integer, a `PRIMARY KEY` (ensuring unique values for each row, acting like a serial number), and `AUTOINCREMENT` (automatically assigns a new, unique ID for each new entry).
*   `$COLUMN_USERNAME TEXT`: Defines a `username` column to store text.
*   `$COLUMN_PASSWORD TEXT`: Defines a `password` column to store text.
*   `db?.execSQL(createTableQuery)`: Executes the SQL query on the database.

#### Step 4: `onUpgrade` - Drop Table

The `onUpgrade` method is called when the database version increases (i.e., `DATABASE_VERSION` constant is incremented). This typically happens when you modify the database schema (e.g., add new columns, tables). For simplicity in this example, we'll drop the existing table and recreate it. In a production app, you would perform schema migration (e.g., `ALTER TABLE`) to preserve existing data.

```kotlin
// DatabaseHelper.kt (continued)
// ... (class definition, companion object, onCreate) ...

    override fun onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int) {
        val dropTableQuery = "DROP TABLE IF EXISTS $TABLE_NAME"
        db?.execSQL(dropTableQuery)
        onCreate(db) // Recreate the table
    }

    // ... (insertUser and readUser functions) ...
```

*   `DROP TABLE IF EXISTS $TABLE_NAME`: SQL command to remove a table if it exists.
*   `onCreate(db)`: After dropping, we call `onCreate` to rebuild the table with the new schema (if any).

#### Step 5: `insertUser` Function

This function will handle inserting new user credentials into our database.

```kotlin
// DatabaseHelper.kt (continued)
// ... (class definition, companion object, onCreate, onUpgrade) ...

    fun insertUser(username: String, password: String): Long {
        val db = writableDatabase // Get a writable instance of the database
        val values = ContentValues().apply {
            put(COLUMN_USERNAME, username)
            put(COLUMN_PASSWORD, password)
        }
        // Insert the new row, returning the primary key value of the new row
        val insertedRowId = db.insert(TABLE_NAME, null, values)
        db.close() // Close the database connection
        return insertedRowId
    }

    // ... (readUser function will be added next) ...
```

*   `writableDatabase`: Returns a `SQLiteDatabase` object that allows for data modification (insert, update, delete).
*   `ContentValues`: A `HashMap`-like object used to store a set of values that the `insert` or `update` method can process. We use `apply` to set key-value pairs (`COLUMN_USERNAME` to `username`, `COLUMN_PASSWORD` to `password`).
*   `db.insert(TABLE_NAME, null, values)`: Inserts the `values` into `TABLE_NAME`. The second parameter (`null`) is for `nullColumnHack` which is typically `null`.
*   Returns `Long`: The `insert` method returns the row ID of the newly inserted row, or `-1` if an error occurred.
*   `db.close()`: It's crucial to close the database connection after operations to release resources.

#### Step 6: `readUser` Function

This function will be used during the login process to verify if a given username and password exist in the database.

```kotlin
// DatabaseHelper.kt (continued)
// ... (class definition, companion object, onCreate, onUpgrade, insertUser) ...

    fun readUser(username: String, password: String): Boolean {
        val db = readableDatabase // Get a readable instance of the database
        var userExists = false
        var cursor: Cursor? = null

        try {
            val selection = "$COLUMN_USERNAME = ? AND $COLUMN_PASSWORD = ?"
            val selectionArgs = arrayOf(username, password)

            cursor = db.query(
                TABLE_NAME,      // The table to query
                null,            // The array of columns to return (null returns all columns)
                selection,       // The columns for the WHERE clause
                selectionArgs,   // The values for the WHERE clause
                null,            // don't group the rows
                null,            // don't filter by row groups
                null             // The sort order
            )

            // Cursor.count returns the number of rows in the cursor
            // If count > 0, it means a matching user was found
            userExists = (cursor != null && cursor.count > 0)

        } finally {
            cursor?.close() // Always close the cursor to release resources
            db.close() // Always close the database connection
        }
        return userExists
    }
}
```

*   `readableDatabase`: Returns a `SQLiteDatabase` object that allows only read operations.
*   `db.query(...)`: This method is used to query the database.
    *   `TABLE_NAME`: The table to query.
    *   `null` for columns: Retrieves all columns.
    *   `selection`: The `WHERE` clause of the SQL query. `?` are placeholders.
    *   `selectionArgs`: An array of values that will replace the `?` in the `selection` clause in order.
*   `Cursor`: An interface that provides random read-write access to the result set returned by a database query. It acts as a pointer to the rows.
*   `cursor.count > 0`: If the cursor contains more than zero rows, it means a user matching the provided credentials was found.
*   `cursor?.close()` and `db.close()`: Important for resource management. The `finally` block ensures they are always closed, even if an exception occurs.

With our `DatabaseHelper` class complete, we can now integrate its functions into our activities.

## Integrating Logic into Activities

Now we will connect our `DatabaseHelper` to the UI elements in `SignupActivity` and `LoginActivity` to handle user interactions.

### `SignupActivity.kt`

This activity will handle new user registrations.

```kotlin
// SignupActivity.kt
package com.example.loginsignupsql

import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupsql.databinding.ActivitySignupBinding

class SignupActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySignupBinding
    private lateinit var databaseHelper: DatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivitySignupBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseHelper = DatabaseHelper(this) // Initialize DatabaseHelper

        // Handle Signup Button Click
        binding.signupButton.setOnClickListener {
            val username = binding.signupUsername.text.toString()
            val password = binding.signupPassword.text.toString()

            if (username.isNotEmpty() && password.isNotEmpty()) {
                signupDatabase(username, password)
            } else {
                Toast.makeText(this, "Please fill all fields", Toast.LENGTH_SHORT).show()
            }
        }

        // Handle Login Redirect Click
        binding.loginRedirect.setOnClickListener {
            val intent = Intent(this, LoginActivity::class.java)
            startActivity(intent)
            finish() // Finish SignupActivity so user can't go back to it from Login
        }
    }

    private fun signupDatabase(username: String, password: String) {
        val insertedRowId = databaseHelper.insertUser(username, password)

        if (insertedRowId != -1L) {
            Toast.makeText(this, "Signup successful!", Toast.LENGTH_SHORT).show()
            // Redirect to Login Activity on successful signup
            val intent = Intent(this, LoginActivity::class.java)
            startActivity(intent)
            finish()
        } else {
            Toast.makeText(this, "Signup failed. User might already exist.", Toast.LENGTH_SHORT).show()
        }
    }
}
```

*   **View Binding Setup:** `ActivitySignupBinding.inflate(layoutInflater)` and `setContentView(binding.root)` are used to initialize View Binding.
*   **DatabaseHelper Initialization:** An instance of `DatabaseHelper` is created, passing the `Context`.
*   **Signup Button Logic:**
    *   On button click, retrieve text from `signupUsername` and `signupPassword` `EditText` fields.
    *   Basic validation: Check if fields are not empty.
    *   Call `signupDatabase` function.
*   **`signupDatabase` Function:**
    *   Calls `databaseHelper.insertUser()`.
    *   Checks the `insertedRowId`: if it's not `-1L` (meaning insertion was successful), shows a success `Toast` and redirects to `LoginActivity` using an `Intent`. `finish()` prevents going back to signup.
    *   If `insertedRowId` is `-1L`, shows a "Signup failed" `Toast`.
*   **Login Redirect Logic:**
    *   On `loginRedirect` `TextView` click, creates an `Intent` to `LoginActivity` and starts it.

### `LoginActivity.kt`

This activity will handle user logins.

```kotlin
// LoginActivity.kt
package com.example.loginsignupsql

import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupsql.databinding.ActivityLoginBinding

class LoginActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLoginBinding
    private lateinit var databaseHelper: DatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseHelper = DatabaseHelper(this) // Initialize DatabaseHelper

        // Handle Login Button Click
        binding.loginButton.setOnClickListener {
            val username = binding.loginUsername.text.toString()
            val password = binding.loginPassword.text.toString()

            if (username.isNotEmpty() && password.isNotEmpty()) {
                loginDatabase(username, password)
            } else {
                Toast.makeText(this, "Please fill all fields", Toast.LENGTH_SHORT).show()
            }
        }

        // Handle Signup Redirect Click
        binding.signupRedirect.setOnClickListener {
            val intent = Intent(this, SignupActivity::class.java)
            startActivity(intent)
            finish() // Finish LoginActivity so user can't go back to it from Signup
        }
    }

    private fun loginDatabase(username: String, password: String) {
        val userExists = databaseHelper.readUser(username, password)

        if (userExists) {
            Toast.makeText(this, "Login successful!", Toast.LENGTH_SHORT).show()
            // Redirect to Main Activity on successful login
            val intent = Intent(this, MainActivity::class.java)
            startActivity(intent)
            finish() // Finish LoginActivity
        } else {
            Toast.makeText(this, "Login failed. Invalid credentials.", Toast.LENGTH_SHORT).show()
        }
    }
}
```

*   **View Binding and DatabaseHelper Setup:** Similar to `SignupActivity`.
*   **Login Button Logic:**
    *   On button click, retrieve text from `loginUsername` and `loginPassword` `EditText` fields.
    *   Basic validation: Check if fields are not empty.
    *   Call `loginDatabase` function.
*   **`loginDatabase` Function:**
    *   Calls `databaseHelper.readUser()`.
    *   Checks the `userExists` boolean: if `true`, shows a success `Toast` and redirects to `MainActivity`.
    *   If `false`, shows a "Login failed" `Toast`.
*   **Signup Redirect Logic:**
    *   On `signupRedirect` `TextView` click, creates an `Intent` to `SignupActivity` and starts it.

## Running the Application and Database Inspection

Now that all the code is in place, let's run the application and see our login/signup system in action.

### Testing the Application

1.  Run the app on an emulator or physical device.
2.  The `LoginActivity` should appear first.
3.  Since you haven't registered, click the "Not yet registered? Signup" text.
4.  On the `SignupActivity` screen, enter a username (e.g., `testuser`) and a password (e.g., `testpass`).
5.  Click the "Sign Up" button. You should see a "Signup successful!" toast, and the app will automatically redirect you back to the `LoginActivity`.
6.  In the `LoginActivity`, enter the same credentials (`testuser`, `testpass`).
7.  Click the "Login" button. You should see a "Login successful!" toast, and the app will transition to the `MainActivity` (the "Welcome! You are logged in." screen).
8.  Try entering incorrect credentials, and you'll see a "Login failed" toast.

### Accessing the SQLite Database

To visually inspect the data stored in your SQLite database on the emulator:

1.  **Install SQLite Browser Plugin (Recommended):**
    *   Go to `File` -> `Settings` (or `Android Studio` -> `Preferences` on Mac).
    *   Navigate to `Plugins`.
    *   Search for "Database Inspector" (built-in) or a third-party plugin like "Simple SQLite Browser". The "Database Inspector" is now the standard way.
2.  **Run your app** on an emulator.
3.  Open the **Database Inspector** window (usually found at the bottom of Android Studio).
4.  Select your running app process from the dropdown.
5.  You should see "UserDatabase" listed under "Databases". Expand it.
6.  You will see a table named `data`. Double-click on it.
7.  The plugin will display the contents of your `data` table, showing the `id`, `username`, and `password` columns, including the user you just registered.

This direct access to the database confirms that your user data is being correctly stored and retrieved.

This concludes our chapter on building a login and signup system using SQLite in Android Studio with Kotlin. You now have a foundational understanding of local database operations, which is a crucial skill for many Android applications.