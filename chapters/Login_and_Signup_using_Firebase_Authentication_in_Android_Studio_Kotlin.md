# Login and Signup using Firebase Authentication in Android Studio ｜ Kotlin

Welcome to the first chapter in our Kotlin intermediate series! In this section, we will delve into creating a robust login and signup system for your Android application using Firebase Authentication. This method provides a secure and efficient way to handle user accounts, primarily focusing on email and password authentication.

## Understanding Firebase Authentication

Before we begin, it's crucial to understand the distinction between Firebase Authentication and other data storage solutions like Firebase Realtime Database or SQLite:

*   **Firebase Authentication:** This service is specifically designed for user authentication purposes. It allows you to manage user accounts, handling signup and sign-in processes. Crucially, it **only stores basic authentication credentials** like email and password. You cannot store additional user details (e.g., name, phone number) directly within Firebase Authentication.
*   **Firebase Realtime Database (or Firestore, SQLite):** These are full-fledged database solutions. They allow you to create "tables" or "collections" where you can store a wide array of user details, including name, email, password (hashed, not plain text), phone number, and any other custom data. While you can certainly use these databases to manage user credentials as part of a broader data schema, Firebase Authentication offers a streamlined, secure, and often simpler approach for the core login/signup flow.

For this chapter, we will focus exclusively on Firebase Authentication for its primary purpose: handling user sign-ups and sign-ins based on email and password.

## Project Setup and Prerequisites

Let's begin by setting up our Android Studio project and configuring essential elements.

### 1. Create a New Android Studio Project

1.  Open Android Studio.
2.  Select "New Project".
3.  Choose "Empty Views Activity".
4.  Click "Next".
5.  Name the project: `Login_Signup_Auth`.
6.  Click "Finish".

### 2. Configure Colors

We'll add a couple of custom colors to `colors.xml` for our UI elements.

1.  Navigate to `app/res/values/colors.xml`.
2.  Add the following color definitions:

    ```xml
    <color name="green">#4FA853</color>
    <color name="pink">#E05D5D</color>
    ```

### 3. Update Themes

Modify `themes.xml` to use our newly defined colors for the primary variant and status bar.

1.  Navigate to `app/res/values/themes.xml`.
2.  Uncomment the `colorPrimaryVariant` item if it's commented out.
3.  Add or modify the following lines within the `<style>` tag:

    ```xml
    <item name="colorPrimaryVariant">@color/green</item>
    <item name="android:statusBarColor">@color/green</item>
    ```

### 4. Enable View Binding

View Binding is a feature that allows you to more easily write code that interacts with views.

1.  Navigate to `app/build.gradle (Module :app)`.
2.  Inside the `android { ... }` block, add the following:

    ```gradle
    buildFeatures {
        viewBinding true
    }
    ```
3.  Click "Sync Now" in the top right corner.

### 5. Prepare Backgrounds and Custom Edit Text Border

While the full background XML isn't provided here, assume you have two background drawables (e.g., `signup_background.xml` and `login_background.xml`) that you would copy into your `res/drawable` folder.

Next, we'll create a custom drawable for our `EditText` fields to give them a fancy green border.

1.  Right-click on the `drawable` folder (`app/res/drawable`).
2.  Select "New" > "Drawable Resource File".
3.  Name the file: `edit_text_border`.
4.  Change the root element from `selector` to `shape`.
5.  Click "OK".
6.  Edit `edit_text_border.xml` to define a rectangular shape with a green stroke and curved corners:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
        android:shape="rectangle">
        <stroke
            android:color="@color/green"
            android:width="2dp"/>
        <corners
            android:radius="20dp"/>
    </shape>
    ```

## Firebase Integration

Now, let's connect our project to Firebase and enable email/password authentication.

### 1. Connect to Firebase Project

1.  In Android Studio, go to "Tools" > "Firebase".
2.  The Firebase Assistant pane will open. Select "Authentication" > "Authentication using a custom authentication system".
3.  Follow the two steps:
    *   **Step 1: Connect to Firebase.**
        *   Click the "Connect to Firebase" button. This will automatically open the Firebase Console in your browser.
        *   Make sure you are signed into your Google account.
        *   Click "Add project".
        *   Enter a name for your Firebase project (e.g., `LoginSignupApp`).
        *   Click "Continue".
        *   (Optional) Disable Google Analytics if you wish to speed up project creation.
        *   Click "Create project" and wait for it to finish.
        *   Once created, click "Continue".
        *   Back in Android Studio, click "Connect". Step 1 should now show as connected.
    *   **Step 2: Add the Firebase Authentication SDK to your app.**
        *   Click the "Add the Firebase Authentication SDK to your app" button.
        *   Accept the changes to your `build.gradle` files.

### 2. Enable Email/Password Sign-in Method

After connecting your app, you need to enable the specific authentication method in the Firebase Console.

1.  Go back to the Firebase Console (console.firebase.google.com).
2.  Select your project (e.g., `LoginSignupApp`).
3.  In the left-hand navigation, click "Authentication".
4.  Click "Get started".
5.  Under the "Sign-in method" tab, select "Email/Password".
6.  Enable the "Email/Password" provider toggle.
7.  Click "Save".

You will now see "Email/Password" listed as an enabled sign-in provider. The "Users" tab will currently be empty, but it will populate once users register.

## User Interface (UI) Design

We will create three activities: `SignUpActivity` (where users register), `LoginActivity` (where users sign in), and `MainActivity` (the screen after successful login).

### 1. Create Activities

1.  Right-click on your package name (e.g., `com.example.loginsignupauth`).
2.  Select "New" > "Activity" > "Empty Views Activity".
3.  Name the first activity: `SignUpActivity`. **Do NOT tick "Launcher Activity" for this one.**
4.  Click "Finish".
5.  Repeat the steps for the `LoginActivity`. **This time, tick "Launcher Activity".**
6.  Repeat for `MainActivity`. **Do NOT tick "Launcher Activity" for this one.**

### 2. Configure `AndroidManifest.xml`

Since we want `LoginActivity` to be the first screen, we need to ensure its `intent-filter` is correctly set.

1.  Open `AndroidManifest.xml`.
2.  Locate the `<activity>` tag for `LoginActivity`. It should have an `intent-filter` like this:

    ```xml
    <activity
        android:name=".LoginActivity"
        android:exported="true">
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
    </activity>
    ```
3.  Ensure that `MainActivity` and `SignUpActivity` do **not** have this `intent-filter`. If `MainActivity` initially had it (from project creation), remove it.

This setup ensures that when the app is opened, `LoginActivity` is displayed first.

### 3. Design `activity_signup.xml`

Open `app/res/layout/activity_signup.xml`. We'll use a `ConstraintLayout` as the parent.

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/signup_background"
    tools:context=".SignUpActivity">

    <EditText
        android:id="@+id/signup_email"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:hint="Email"
        android:inputType="textEmailAddress"
        android:background="@drawable/edit_text_border"
        android:padding="12dp"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintVertical_bias="0.3"
        app:layout_constraintWidth_percent="0.8"/>

    <EditText
        android:id="@+id/signup_password"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:hint="Password"
        android:inputType="textPassword"
        android:background="@drawable/edit_text_border"
        android:padding="12dp"
        android:layout_marginTop="16dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_email"
        app:layout_constraintWidth_percent="0.8"/>

    <Button
        android:id="@+id/signup_button"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:text="Sign Up"
        android:textColor="@android:color/white"
        android:backgroundTint="@color/green"
        android:layout_marginTop="24dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_password"
        app:layout_constraintWidth_percent="0.6"/>

    <TextView
        android:id="@+id/login_text"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Already registered? Login"
        android:textColor="@color/pink"
        android:layout_marginTop="24dp"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/signup_button"/>

</androidx.constraintlayout.widget.ConstraintLayout>
```

**Key Design Notes:**

*   **`android:background="@drawable/signup_background"`**: Applies your custom background.
*   **`EditText`**:
    *   `android:inputType="textEmailAddress"`: Suggests email input format for the keyboard.
    *   `android:inputType="textPassword"`: Hides characters as they are typed.
    *   `android:background="@drawable/edit_text_border"`: Applies our custom border.
    *   **`android:layout_width="0dp"` with `app:layout_constraintWidth_percent="0.8"`**: This is a common ConstraintLayout pattern. Setting `layout_width` to `0dp` (MATCH_CONSTRAINT) allows the width to be determined by constraints, in this case, 80% of the parent's width.
*   **`TextView`**: `login_text` will be used to navigate to the Login screen.

### 4. Design `activity_login.xml`

Copy all the content from `activity_signup.xml` into `activity_login.xml`. Then, make the following modifications:

1.  Change the background: `android:background="@drawable/login_background"`
2.  Update IDs and text for consistency:
    *   Email `EditText`: `android:id="@+id/login_email"`
    *   Password `EditText`: `android:id="@+id/login_password"`
    *   Button: `android:id="@+id/login_button"`, `android:text="Login"`
    *   TextView: `android:id="@+id/signup_text"`, `android:text="Not yet registered? Signup"`

### 5. Design `activity_main.xml`

This activity will be a simple placeholder screen that appears after a successful login.

```xml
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
        android:text="Welcome to Main Activity!"
        android:textSize="24sp"
        android:textStyle="bold"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
```

## Kotlin Logic for Authentication

Now that our UI is ready, let's implement the core logic for signup and login in our Kotlin files.

### 1. `SignUpActivity.kt` - User Registration

The `SignUpActivity.kt` will handle the user registration process. The logic involves four main steps: setting up view binding, initializing Firebase Authentication, implementing the `createUserWithEmailAndPassword` method, and handling navigation.

```kotlin
package com.example.loginsignupauth

import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupauth.databinding.ActivitySignupBinding
import com.google.firebase.auth.FirebaseAuth

class SignUpActivity : AppCompatActivity() {

    private lateinit var binding: ActivitySignupBinding
    private lateinit var firebaseAuth: FirebaseAuth

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Step 1: Set up View Binding
        binding = ActivitySignupBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Step 2: Initialize Firebase Auth
        firebaseAuth = FirebaseAuth.getInstance()

        // Step 3: Implement Firebase Auth Method for Signup Button
        binding.signupButton.setOnClickListener {
            val email = binding.signupEmail.text.toString()
            val password = binding.signupPassword.text.toString()

            if (email.isNotEmpty() && password.isNotEmpty()) {
                firebaseAuth.createUserWithEmailAndPassword(email, password)
                    .addOnCompleteListener(this) { task ->
                        if (task.isSuccessful) {
                            Toast.makeText(this, "Sign up successful", Toast.LENGTH_SHORT).show()
                            val intent = Intent(this, LoginActivity::class.java)
                            startActivity(intent)
                            finish() // Clear SignUpActivity from back stack
                        } else {
                            // If sign up fails, display a message to the user.
                            Toast.makeText(this, "Sign up failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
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
            finish() // Clear SignUpActivity from back stack
        }
    }
}
```

**Explanation of Logic:**

*   **View Binding:** `ActivitySignupBinding.inflate(layoutInflater)` creates an instance of the binding class for `activity_signup.xml`, allowing easy access to views via `binding.viewId`.
*   **Firebase Auth Initialization:** `FirebaseAuth.getInstance()` retrieves the default `FirebaseAuth` instance, which is our entry point to Firebase authentication.
*   **Signup Button Listener:**
    *   It retrieves the `email` and `password` entered by the user.
    *   **Validation:** An `if` condition checks if both fields are non-empty. If either is empty, a toast message prompts the user.
    *   **`createUserWithEmailAndPassword()`:** This is the core Firebase method that attempts to create a new user account.
    *   **`addOnCompleteListener()`:** This listener checks the result of the `createUserWithEmailAndPassword` operation.
        *   If `task.isSuccessful` is true, the user is created in Firebase Authentication, a "Sign up successful" toast appears, and the user is redirected to `LoginActivity` using an `Intent`. `finish()` ensures that `SignUpActivity` is removed from the back stack.
        *   If `task.isSuccessful` is false, a "Sign up failed" toast is displayed, often including the error message from `task.exception?.message` for debugging.
*   **Login Text Listener:** When the user clicks "Already registered? Login", an `Intent` redirects them to `LoginActivity`, also calling `finish()`.

### 2. `LoginActivity.kt` - User Login

The `LoginActivity.kt` will handle user sign-in. The structure is very similar to `SignUpActivity.kt`, but it uses a different Firebase Authentication method for logging in.

```kotlin
package com.example.loginsignupauth

import android.content.Intent
import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.loginsignupauth.databinding.ActivityLoginBinding
import com.google.firebase.auth.FirebaseAuth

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

        // Step 3: Implement Firebase Auth Method for Login Button
        binding.loginButton.setOnClickListener {
            val email = binding.loginEmail.text.toString()
            val password = binding.loginPassword.text.toString()

            if (email.isNotEmpty() && password.isNotEmpty()) {
                firebaseAuth.signInWithEmailAndPassword(email, password)
                    .addOnCompleteListener(this) { task ->
                        if (task.isSuccessful) {
                            Toast.makeText(this, "Login successful", Toast.LENGTH_SHORT).show()
                            val intent = Intent(this, MainActivity::class.java)
                            startActivity(intent)
                            finish() // Clear LoginActivity from back stack
                        } else {
                            // If login fails, display a message to the user.
                            Toast.makeText(this, "Login failed: ${task.exception?.message}", Toast.LENGTH_LONG).show()
                        }
                    }
            } else {
                Toast.makeText(this, "Please enter email and password", Toast.LENGTH_SHORT).show()
            }
        }

        // Step 4: Set Intent on Signup Text View
        binding.signupText.setOnClickListener {
            val intent = Intent(this, SignUpActivity::class.java)
            startActivity(intent)
            finish() // Clear LoginActivity from back stack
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

**Explanation of Logic:**

*   The binding and Firebase Auth initialization steps are identical to `SignUpActivity.kt`.
*   **Login Button Listener:**
    *   Similar validation for non-empty email and password.
    *   **`signInWithEmailAndPassword()`:** This is the key Firebase method for logging in an existing user.
    *   **`addOnCompleteListener()`:**
        *   If `task.isSuccessful`, the user is logged in, a "Login successful" toast appears, and the user is redirected to `MainActivity`. `finish()` clears `LoginActivity`.
        *   If `task.isSuccessful` is false, a "Login failed" toast is displayed, again often including the specific error.
*   **Signup Text Listener:** Clicking "Not yet registered? Signup" navigates back to `SignUpActivity`.
*   **`onStart()` Method (Optional Auto-login):** This `onStart()` override is a common practice to check if a user is already authenticated when `LoginActivity` is launched. If `firebaseAuth.currentUser` is not `null`, it means a user is already logged in, and they are immediately redirected to `MainActivity`, bypassing the login screen.

## Conclusion

By following these steps, you have successfully implemented a basic yet functional login and signup system using Firebase Authentication in your Android application. Users can now register with an email and password, and then log in using those credentials. The Firebase Console will show the list of registered users, managing their authentication for you.

You can further enhance this by adding features like password reset, social media logins (Google, Facebook), and integrating user data with a Realtime Database or Cloud Firestore once the user is authenticated. For instance, after a successful login to `MainActivity`, you might want to display user-specific data fetched from a database.

Feel free to add a logout button in your `MainActivity` that calls `firebaseAuth.signOut()` and redirects the user back to the `LoginActivity`, ensuring a complete user flow.