# Types of Login and Signup in Android Studio using Kotlin ｜ Authentication, SQLite, Firebase Realtime

## Introduction to User Authentication in Android

This chapter serves as a comprehensive guide to implementing user login and signup functionalities within Android applications using Kotlin. As part of our Kotlin Intermediate series, we will explore three distinct and widely used methods for managing user authentication: Firebase Authentication, SQLite local database, and Firebase Realtime Database. Each method offers unique advantages and is suitable for different application requirements, from simple email/password verification to robust data storage solutions.

By the end of this chapter, you will understand the core concepts behind each authentication mechanism and be able to implement them effectively in your Android projects. Future topics in this series will include CRUD operations in Firebase, advanced SQLite functionalities, and the development of intermediate projects like notes apps, weather apps, and news apps.

## Common Android Project Setup

Before diving into specific authentication methods, several foundational steps are common to all three approaches. Completing these once will streamline the setup for each method.

1.  **Create a New Android Studio Project**:
    *   Start by creating a new Android Studio project.
    *   Choose "Empty Views Activity."
    *   Name the project appropriately (e.g., "LoginSignupAuth", "LoginSignupSQL", "LoginSignupFRD" for individual practice, or a single project that integrates all).
    *   Select Kotlin as the language.

2.  **Configure `colors.xml` and `themes.xml`**:
    *   Open `app/res/values/colors.xml`.
    *   Add custom colors for your UI theme. For instance:
        ```xml
        <color name="green">#4FA853</color>
        <color name="pink">#E05D5D</color>
        <color name="blue">#007BFF</color>
        ```
    *   Open `app/res/values/themes.xml`.
    *   Modify theme attributes to use your new colors. The exact colors used (`green`, `blue`) will vary slightly depending on the authentication method's example, but the principle is the same:
        ```xml
        <item name="colorPrimary">@color/green</item>
        <item name="colorPrimaryVariant">@color/green</item>
        <item name="android:statusBarColor">@color/green</item>
        ```

3.  **Enable View Binding**:
    *   View Binding simplifies interaction with UI elements by generating a binding class for each XML layout file.
    *   Open `app/build.gradle` (Module: app).
    *   Inside the `android` block, add `buildFeatures { viewBinding true }`.
    *   Sync the project with Gradle files.

4.  **Create Custom Drawable for EditText Borders**:
    *   This drawable provides a consistent and styled border for your input fields.
    *   Right-click on the `drawable` folder -> New -> Drawable Resource File.
    *   Name it `edit_text_border.xml`.
    *   Set the root element to `<shape>`.
    *   Add the following XML:
        ```xml
        <?xml version="1.0" encoding="utf-8"?>
        <shape xmlns:android="http://schemas.android.com/apk/res/android"
            android:shape="rectangle">
            <stroke
                android:width="2dp"
                android:color="@color/green" /> <!-- Or @color/blue for FRD -->
            <corners android:radius="20dp" />
        </shape>
        ```

5.  **Add Backgrounds (Optional)**:
    *   You can create custom backgrounds for your login/signup screens to enhance the UI. While the original transcript suggests copying and pasting images, it's generally recommended to create these backgrounds using XML drawables or Jetpack Compose for better scalability and performance.

6.  **Create Activities**:
    *   You will typically need three activities for each authentication flow:
        *   `SignupActivity` (Empty Activity)
        *   `LoginActivity` (Empty Activity): **Crucially, tick "Launcher Activity" during creation for `LoginActivity`, as this will be the first screen users see.**
        *   `MainActivity` (Empty Activity): This activity will serve as the screen users see after successful login.

7.  **Configure `AndroidManifest.xml`**:
    *   Ensure the correct activity is set as the launcher. If `MainActivity` was initially set as the launcher, remove its `<intent-filter>` block.
    *   Verify that `LoginActivity` has the following `<intent-filter>`:
        ```xml
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
        ```

## Method 1: Firebase Authentication (Email and Password)

Firebase Authentication provides a robust and easy-to-implement solution for managing user accounts. This section focuses on using Firebase Authentication specifically for email and password-based login and signup.

### Overview

Firebase Authentication is primarily designed for user authentication purposes. It allows you to create and manage user accounts, specifically storing only email and password credentials. Unlike a full-fledged database, you cannot store additional user details (like name, phone number, etc.) directly within Firebase Authentication. For storing such profile data, you would typically integrate with another Firebase service like Firebase Realtime Database or Cloud Firestore.

### Firebase Console Setup

1.  **Connect Android Project to Firebase**:
    *   In Android Studio, go to `Tools` -> `Firebase`.
    *   Select "Authentication" and then "Authenticate using a custom authentication system."
    *   Click "Connect to Firebase." This will open the Firebase Console in your browser.
    *   Sign in to Firebase.
    *   Click "Add project" and follow the prompts to create a new Firebase project. You can disable Google Analytics for quicker setup if it's a practice project.
    *   Once the project is created, click "Connect" in Android Studio.
    *   Add the Firebase Authentication dependency to your `app/build.gradle` file when prompted.

2.  **Enable Email/Password Sign-in Method**:
    *   Go to your Firebase project in the Firebase Console.
    *   Navigate to "Authentication" in the left sidebar.
    *   Click "Get started."
    *   Select the "Email/Password" provider.
    *   Enable it and click "Save."

### App Structure & Design

The UI design will leverage the common setup.

1.  **Design `activity_signup.xml`**:
    *   Use a `ConstraintLayout`.
    *   Add two `EditText` fields for `email` and `password`.
        *   Set `id`s (e.g., `signupEmail`, `signupPassword`).
        *   Apply the `edit_text_border` drawable as background.
        *   Set `inputType="textPassword"` for the password field.
    *   Add a `Button` for signup.
        *   Set `id` (e.g., `signupButton`).
        *   Set `text` (e.g., "SIGN UP").
    *   Add a `TextView` to redirect to login.
        *   Set `id` (e.g., `loginText`).
        *   Set `text` (e.g., "Already Registered? Login").

2.  **Design `activity_login.xml`**:
    *   Copy the content of `activity_signup.xml` and paste it into `activity_login.xml`.
    *   Modify `id`s (e.g., `loginEmail`, `loginPassword`, `loginButton`, `signupText`).
    *   Change button text to "LOGIN".
    *   Change text view text to "Not yet Registered? Signup".
    *   Adjust `ConstraintLayout` constraints to reflect the new IDs.

3.  **Design `activity_main.xml`**:
    *   Design it as desired (e.g., a simple "Welcome" message or a logout button) to signify successful login.

### Kotlin Logic: `SignupActivity.kt`

The logic for signup involves four key steps:

1.  **Set up View Binding**: Initialize the binding object to access UI elements.
2.  **Initialize Firebase Authentication**: Get an instance of `FirebaseAuth`.
3.  **Implement Firebase Auth Method**: Define what happens when the signup button is clicked.
4.  **Set Intent on Redirect Text View**: Handle navigation to the login screen.

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.auth.FirebaseAuth
import com.example.loginsignupauth.databinding.ActivitySignupBinding // Adjust package name

class SignupActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySignupBinding
    private lateinit var firebaseAuth: FirebaseAuth

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Step 1: Set up View Binding
        binding = ActivitySignupBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Step 2: Initialize Firebase Auth
        firebaseAuth = FirebaseAuth.getInstance()

        // Step 3: Set Firebase Auth Method on Signup Button
        binding.signupButton.setOnClickListener {
            val email = binding.signupEmail.text.toString().trim()
            val password = binding.signupPassword.text.toString().trim()

            if (email.isNotBlank() && password.isNotBlank()) {
                firebaseAuth.createUserWithEmailAndPassword(email, password)
                    .addOnCompleteListener(this) { task ->
                        if (task.isSuccessful) {
                            Toast.makeText(this, "Signup successful", Toast.LENGTH_SHORT).show()
                            val intent = Intent(this, LoginActivity::class.java)
                            startActivity(intent)
                            finish() // Clear previous activity
                        } else {
                            Toast.makeText(this, "Signup failed: ${task.exception?.message}", Toast.LENGTH_SHORT).show()
                        }
                    }
            } else {
                Toast.makeText(this, "Please enter email and password", Toast.LENGTH_SHORT).show()
            }
        }

        // Step 4: Set Intent on Login Text View
        binding.loginText.setOnClickListener {
            val intent = Intent(this, LoginActivity::class.java)
            startActivity(intent)
            finish() // Clear previous activity
        }
    }
}
```

### Kotlin Logic: `LoginActivity.kt`

The `LoginActivity.kt` logic mirrors `SignupActivity.kt` with a crucial difference in the Firebase authentication method used (`signInWithEmailAndPassword`). It also includes an optional auto-login feature.

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.auth.FirebaseAuth
import com.example.loginsignupauth.databinding.ActivityLoginBinding // Adjust package name

class LoginActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLoginBinding
    private lateinit var firebaseAuth: FirebaseAuth

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Step 1: Set up View Binding
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Step 2: Initialize Firebase Auth
        firebaseAuth = FirebaseAuth.getInstance()

        // Step 3: Set Firebase Auth Method on Login Button
        binding.loginButton.setOnClickListener {
            val email = binding.loginEmail.text.toString().trim()
            val password = binding.loginPassword.text.toString().trim()

            if (email.isNotBlank() && password.isNotBlank()) {
                firebaseAuth.signInWithEmailAndPassword(email, password)
                    .addOnCompleteListener(this) { task ->
                        if (task.isSuccessful) {
                            Toast.makeText(this, "Login successful", Toast.LENGTH_SHORT).show()
                            val intent = Intent(this, MainActivity::class.java) // Redirect to MainActivity
                            startActivity(intent)
                            finish()
                        } else {
                            Toast.makeText(this, "Login failed: ${task.exception?.message}", Toast.LENGTH_SHORT).show()
                        }
                    }
            } else {
                Toast.makeText(this, "Please enter email and password", Toast.LENGTH_SHORT).show()
            }
        }

        // Step 4: Set Intent on Signup Text View
        binding.signupText.setOnClickListener {
            val intent = Intent(this, SignupActivity::class.java)
            startActivity(intent)
            finish()
        }
    }

    // Optional: Auto-login if user is already signed in
    override fun onStart() {
        super.onStart()
        if (firebaseAuth.currentUser != null) {
            val intent = Intent(this, MainActivity::class.java)
            startActivity(intent)
            finish()
        }
    }
}
```

### Testing the Implementation

Run the app on an emulator or a physical device:

1.  The `LoginActivity` will be displayed first.
2.  Click the "Not yet Registered? Signup" text to navigate to the `SignupActivity`.
3.  Enter an email and password, then click "SIGN UP".
4.  A "Signup successful" toast should appear, and you will be redirected to the `LoginActivity`.
5.  In the Firebase Console, navigate to "Authentication" -> "Users" to verify that the new user account has been created.
6.  Enter the same credentials in `LoginActivity` and click "LOGIN".
7.  A "Login successful" toast should appear, and you will be redirected to `MainActivity`.

## Method 2: SQLite Database

SQLite is a lightweight, file-based relational database management system that is integrated directly into Android devices. It allows you to store and manage structured data locally within your application.

### Overview

SQLite is ideal for applications that require local data persistence without needing an internet connection or a remote server. It supports standard SQL queries for operations like inserting, reading, updating, and deleting data. For authentication, SQLite can store usernames and passwords directly in a local table.

### App Structure & Design

The UI design is very similar to the Firebase Authentication example, but generally uses "username" instead of "email" for local storage.

1.  **Design `activity_signup.xml`**:
    *   `EditText` for username (e.g., `signupUsername`).
    *   `EditText` for password (e.g., `signupPassword`).
    *   `Button` for signup (e.g., `signupButton`).
    *   `TextView` to redirect to login (e.g., `loginRedirect`).

2.  **Design `activity_login.xml`**:
    *   `EditText` for username (e.g., `loginUsername`).
    *   `EditText` for password (e.g., `loginPassword`).
    *   `Button` for login (e.g., `loginButton`).
    *   `TextView` to redirect to signup (e.g., `signupRedirect`).

3.  **Design `activity_main.xml`**:
    *   Basic layout for post-login screen.

### Database Helper Class (`DatabaseHelper.kt`)

The `DatabaseHelper` class will encapsulate all SQLite database operations, including table creation, user insertion, and user retrieval.

1.  **Create `DatabaseHelper.kt`**:
    *   Right-click on your package -> New -> Kotlin Class/File.
    *   Name it `DatabaseHelper`.

2.  **Declare Constants**:
    *   Use a `companion object` to define fixed values for database name, version, table name, and column names.

    ```kotlin
    import android.content.ContentValues
    import android.content.Context
    import android.database.Cursor
    import android.database.sqlite.SQLiteDatabase
    import android.database.sqlite.SQLiteOpenHelper

    class DatabaseHelper(context: Context) : SQLiteOpenHelper(
        context,
        DATABASE_NAME,
        null,
        DATABASE_VERSION
    ) {

        companion object {
            private const val DATABASE_NAME = "UserDatabase"
            private const val DATABASE_VERSION = 1
            private const val TABLE_NAME = "data"
            private const val COLUMN_ID = "id"
            private const val COLUMN_USERNAME = "username"
            private const val COLUMN_PASSWORD = "password"
        }

        // ... (rest of the class below)
    }
    ```

3.  **Extend `SQLiteOpenHelper`**:
    *   The `DatabaseHelper` class must extend `SQLiteOpenHelper` and implement its required methods: `onCreate` and `onUpgrade`.

4.  **`onCreate(db: SQLiteDatabase)` - Create Table**:
    *   This method is called when the database is created for the first time.
    *   It defines the SQL query to create the `data` table with `id` (primary key, auto-increment), `username`, and `password` columns.

    ```kotlin
    override fun onCreate(db: SQLiteDatabase?) {
        val createTableQuery = "CREATE TABLE $TABLE_NAME (" +
                "$COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT," +
                "$COLUMN_USERNAME TEXT," +
                "$COLUMN_PASSWORD TEXT)"
        db?.execSQL(createTableQuery)
    }
    ```

5.  **`onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int)` - Drop and Recreate Table**:
    *   This method is called when the database version is increased. It's typically used to drop existing tables and recreate them to apply schema changes.

    ```kotlin
    override fun onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int) {
        db?.execSQL("DROP TABLE IF EXISTS $TABLE_NAME")
        onCreate(db)
    }
    ```

6.  **`insertUser(username: String, password: String)` - Insert New User**:
    *   This function adds a new user record to the database.
    *   `ContentValues` is used to store key-value pairs of column names and their corresponding values.
    *   `writableDatabase.insert()` performs the insertion.

    ```kotlin
    fun insertUser(username: String, password: String): Boolean {
        val db = this.writableDatabase
        val contentValues = ContentValues()
        contentValues.put(COLUMN_USERNAME, username)
        contentValues.put(COLUMN_PASSWORD, password)
        val result = db.insert(TABLE_NAME, null, contentValues)
        db.close()
        return result != -1L // Returns true if insertion was successful
    }
    ```

7.  **`readUser(username: String, password: String)` - Read/Validate User**:
    *   This function checks if a user with the given username and password exists in the database.
    *   `readableDatabase.rawQuery()` executes a SELECT query.
    *   A `Cursor` is used to iterate through the query results.

    ```kotlin
    fun readUser(username: String, password: String): Boolean {
        val db = this.readableDatabase
        val query = "SELECT * FROM $TABLE_NAME WHERE $COLUMN_USERNAME = ? AND $COLUMN_PASSWORD = ?"
        val cursor: Cursor? = db.rawQuery(query, arrayOf(username, password))
        val userExists = cursor?.count ?: 0 > 0
        cursor?.close()
        db.close()
        return userExists
    }
    ```

### Kotlin Logic: `SignupActivity.kt`

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupsql.databinding.ActivitySignupBinding // Adjust package name

class SignupActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySignupBinding
    private lateinit var databaseHelper: DatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivitySignupBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseHelper = DatabaseHelper(this)

        binding.signupButton.setOnClickListener {
            val username = binding.signupUsername.text.toString().trim()
            val password = binding.signupPassword.text.toString().trim()

            if (username.isNotBlank() && password.isNotBlank()) {
                // Check if user already exists
                if (databaseHelper.readUser(username, password)) {
                    Toast.makeText(this, "User already exists", Toast.LENGTH_SHORT).show()
                } else {
                    val isInserted = databaseHelper.insertUser(username, password)
                    if (isInserted) {
                        Toast.makeText(this, "Signup successful", Toast.LENGTH_SHORT).show()
                        val intent = Intent(this, LoginActivity::class.java)
                        startActivity(intent)
                        finish()
                    } else {
                        Toast.makeText(this, "Signup failed", Toast.LENGTH_SHORT).show()
                    }
                }
            } else {
                Toast.makeText(this, "Please enter username and password", Toast.LENGTH_SHORT).show()
            }
        }

        binding.loginRedirect.setOnClickListener {
            val intent = Intent(this, LoginActivity::class.java)
            startActivity(intent)
            finish()
        }
    }
}
```

### Kotlin Logic: `LoginActivity.kt`

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupsql.databinding.ActivityLoginBinding // Adjust package name

class LoginActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLoginBinding
    private lateinit var databaseHelper: DatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseHelper = DatabaseHelper(this)

        binding.loginButton.setOnClickListener {
            val username = binding.loginUsername.text.toString().trim()
            val password = binding.loginPassword.text.toString().trim()

            if (username.isNotBlank() && password.isNotBlank()) {
                val userExists = databaseHelper.readUser(username, password)
                if (userExists) {
                    Toast.makeText(this, "Login successful", Toast.LENGTH_SHORT).show()
                    val intent = Intent(this, MainActivity::class.java)
                    startActivity(intent)
                    finish()
                } else {
                    Toast.makeText(this, "Login failed: Invalid credentials", Toast.LENGTH_SHORT).show()
                }
            } else {
                Toast.makeText(this, "Please enter username and password", Toast.LENGTH_SHORT).show()
            }
        }

        binding.signupRedirect.setOnClickListener {
            val intent = Intent(this, SignupActivity::class.java)
            startActivity(intent)
            finish()
        }
    }
}
```

### Accessing SQLite Database (Emulator)

To view your SQLite database on an Android emulator:

1.  **Install SQLite Browser Plugin**: Ensure you have a SQLite database browser plugin installed in Android Studio (e.g., "Database Inspector" in newer Android Studio versions, or external tools like "DB Browser for SQLite").
2.  **Run the App**: Launch your app on an emulator.
3.  **Open Device File Explorer**: In Android Studio, go to `View` -> `Tool Windows` -> `Device File Explorer`.
4.  **Navigate to Database File**:
    *   Go to `data` -> `data` -> `your.app.package.name` (e.g., `com.example.loginsignupsql`) -> `databases`.
    *   You should find your database file (e.g., `UserDatabase`).
5.  **Pull and Inspect**: Right-click the database file and select "Save As..." to save it to your local machine. Then, open this file with your SQLite database browser to inspect the `data` table and its contents.

## Method 3: Firebase Realtime Database

Firebase Realtime Database is a NoSQL cloud database that stores data in JSON format and synchronizes it in real-time to every connected client.

### Overview

Unlike Firebase Authentication, the Realtime Database allows you to store any type of data (names, usernames, passwords, phone numbers, etc.) in a flexible, tree-like structure. Data is stored in a parent-child format, similar to a JSON object. Its key advantage is real-time synchronization, meaning changes are instantly reflected across all connected clients without manual refreshing.

### Firebase Console Setup

1.  **Connect Android Project to Firebase Realtime Database**:
    *   In Android Studio, go to `Tools` -> `Firebase`.
    *   Select "Realtime Database" and click "Connect."
    *   Create a new Firebase project or select an existing one.
    *   Add the Realtime Database dependency to your `app/build.gradle` file when prompted.

2.  **Create Realtime Database Instance**:
    *   Go to your Firebase project in the Firebase Console.
    *   Navigate to "Realtime Database" in the left sidebar.
    *   Click "Create database."
    *   Choose a starting location.
    *   **Select "Start in test mode"**: This allows unauthenticated read/write access for quick testing. **Note: For production apps, always configure more secure Realtime Database Rules.**
    *   Click "Enable."

### App Structure & Design

The UI design is identical to the SQLite implementation, using EditTexts for username and password, a button, and a redirect TextView. The `edit_text_border.xml` might use `@color/blue` in this project.

1.  **Design `activity_signup.xml`**:
    *   `EditText` for username (e.g., `signupUsername`).
    *   `EditText` for password (e.g., `signupPassword`).
    *   `Button` for signup (e.g., `signupButton`).
    *   `TextView` to redirect to login (e.g., `loginRedirect`).

2.  **Design `activity_login.xml`**:
    *   `EditText` for username (e.g., `loginUsername`).
    *   `EditText` for password (e.g., `loginPassword`).
    *   `Button` for login (e.g., `loginButton`).
    *   `TextView` to redirect to signup (e.g., `signupRedirect`).

3.  **Design `activity_main.xml`**:
    *   Basic layout for post-login screen.

### Data Class (`UserData.kt`)

To structure data for the Realtime Database, a Kotlin data class is used. This class defines the schema for user objects stored in the database. The properties are nullable (`?`) and have default `null` values to accommodate Firebase's data mapping.

1.  **Create `UserData.kt`**:
    *   Right-click on your package -> New -> Kotlin Class/File.
    *   Choose "Data class" and name it `UserData`.

    ```kotlin
    data class UserData(
        val id: String? = null,
        val username: String? = null,
        val password: String? = null
    )
    ```

    *   `id`: A unique identifier for each user (Firebase generates this if `push()` is used).
    *   `username`: The user's chosen username.
    *   `password`: The user's password.

### Kotlin Logic: `SignupActivity.kt`

The `SignupActivity` handles user registration by storing username, password, and a unique ID in the Firebase Realtime Database. It also includes a check to prevent duplicate usernames.

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.database.DataSnapshot
import com.google.firebase.database.DatabaseError
import com.google.firebase.database.ValueEventListener
import com.example.loginsignupfrd.databinding.ActivitySignupBinding // Adjust package name

class SignupActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySignupBinding
    private lateinit var database: FirebaseDatabase
    private lateinit var reference: DatabaseReference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Set up View Binding
        binding = ActivitySignupBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize Firebase Realtime Database
        database = FirebaseDatabase.getInstance()
        reference = database.getReference("users") // "users" is the parent node/database name

        // Set OnClickListener for Signup Button
        binding.signupButton.setOnClickListener {
            val username = binding.signupUsername.text.toString().trim()
            val password = binding.signupPassword.text.toString().trim()

            if (username.isNotBlank() && password.isNotBlank()) {
                signupUser(username, password)
            } else {
                Toast.makeText(this, "All fields are mandatory", Toast.LENGTH_SHORT).show()
            }
        }

        // Set OnClickListener for Login Redirect Text
        binding.loginRedirect.setOnClickListener {
            val intent = Intent(this, LoginActivity::class.java)
            startActivity(intent)
            finish()
        }
    }

    private fun signupUser(username: String, password: String) {
        // Check if username already exists
        reference.orderByChild("username").equalTo(username)
            .addListenerForSingleValueEvent(object : ValueEventListener {
                override fun onDataChange(snapshot: DataSnapshot) {
                    if (snapshot.exists()) {
                        Toast.makeText(this@SignupActivity, "User already exists", Toast.LENGTH_SHORT).show()
                    } else {
                        // Generate a unique ID for the new user
                        val userId = reference.push().key ?: return

                        // Create a UserData object
                        val userData = UserData(userId, username, password)

                        // Save user data to the database under the unique ID
                        reference.child(userId).setValue(userData)
                            .addOnCompleteListener { task ->
                                if (task.isSuccessful) {
                                    Toast.makeText(this@SignupActivity, "Signup successful", Toast.LENGTH_SHORT).show()
                                    val intent = Intent(this@SignupActivity, LoginActivity::class.java)
                                    startActivity(intent)
                                    finish()
                                } else {
                                    Toast.makeText(this@SignupActivity, "Signup failed: ${task.exception?.message}", Toast.LENGTH_SHORT).show()
                                }
                            }
                    }
                }

                override fun onCancelled(error: DatabaseError) {
                    Toast.makeText(this@SignupActivity, "Database Error: ${error.message}", Toast.LENGTH_SHORT).show()
                }
            })
    }
}
```

### Kotlin Logic: `LoginActivity.kt`

The `LoginActivity` handles user login by validating credentials against the data stored in the Firebase Realtime Database.

```kotlin
import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.database.DataSnapshot
import com.google.firebase.database.DatabaseError
import com.google.firebase.database.ValueEventListener
import com.example.loginsignupfrd.databinding.ActivityLoginBinding // Adjust package name

class LoginActivity : AppCompatActivity() {

    private lateinit var binding: ActivityLoginBinding
    private lateinit var database: FirebaseDatabase
    private lateinit var reference: DatabaseReference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Set up View Binding
        binding = ActivityLoginBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize Firebase Realtime Database
        database = FirebaseDatabase.getInstance()
        reference = database.getReference("users")

        // Set OnClickListener for Login Button
        binding.loginButton.setOnClickListener {
            val username = binding.loginUsername.text.toString().trim()
            val password = binding.loginPassword.text.toString().trim()

            if (username.isNotBlank() && password.isNotBlank()) {
                loginUser(username, password)
            } else {
                Toast.makeText(this, "All fields are mandatory", Toast.LENGTH_SHORT).show()
            }
        }

        // Set OnClickListener for Signup Redirect Text
        binding.signupRedirect.setOnClickListener {
            val intent = Intent(this, SignupActivity::class.java)
            startActivity(intent)
            finish()
        }
    }

    private fun loginUser(username: String, password: String) {
        // Query database for user with matching username
        reference.orderByChild("username").equalTo(username)
            .addListenerForSingleValueEvent(object : ValueEventListener {
                override fun onDataChange(snapshot: DataSnapshot) {
                    if (snapshot.exists()) {
                        var loginSuccessful = false
                        for (userSnapshot in snapshot.children) {
                            val userData = userSnapshot.getValue(UserData::class.java)
                            if (userData != null && userData.password == password) {
                                Toast.makeText(this@LoginActivity, "Login successful", Toast.LENGTH_SHORT).show()
                                val intent = Intent(this@LoginActivity, MainActivity::class.java)
                                startActivity(intent)
                                finish()
                                loginSuccessful = true
                                break // Exit loop once user is found and authenticated
                            }
                        }
                        if (!loginSuccessful) {
                            Toast.makeText(this@LoginActivity, "Login failed: Incorrect password", Toast.LENGTH_SHORT).show()
                        }
                    } else {
                        Toast.makeText(this@LoginActivity, "Login failed: User not found", Toast.LENGTH_SHORT).show()
                    }
                }

                override fun onCancelled(error: DatabaseError) {
                    Toast.makeText(this@LoginActivity, "Database Error: ${error.message}", Toast.LENGTH_SHORT).show()
                }
            })
    }
}
```

### Testing the Implementation

Run the app on an emulator or a physical device:

1.  The `LoginActivity` will be displayed first.
2.  Click the "Not yet Registered? Signup" text to navigate to the `SignupActivity`.
3.  Enter a username and password, then click "SIGN UP".
4.  A "Signup successful" toast should appear, and you will be redirected to the `LoginActivity`.
5.  In the Firebase Console, navigate to "Realtime Database" to verify that the new user data has been stored under a unique ID within the "users" node.
6.  Enter the same credentials in `LoginActivity` and click "LOGIN".
7.  A "Login successful" toast should appear, and you will be redirected to `MainActivity`.