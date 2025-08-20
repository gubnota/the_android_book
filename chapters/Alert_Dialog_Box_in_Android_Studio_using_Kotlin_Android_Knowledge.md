# Alert Dialog Box in Android Studio using Kotlin ｜ Android Knowledge

This chapter will guide you through the process of creating a simple Alert Dialog Box in an Android application using Kotlin in Android Studio. We will cover the project setup, UI design, and logic implementation to display a dialog with two options: 'Yes' and 'No'.

## 1. Project Setup

To begin, we'll create a new Android project to house our alert dialog implementation:

1.  Open Android Studio.
2.  Choose "Empty Views Activity" as your project template.
3.  Click "Next".
4.  Name your project "Aller Dialog Box" (or a similar descriptive name, e.g., `AlertDialogSample`).
5.  Click "Finish".

Our objective is to create a button that, when clicked by the user, triggers the appearance of an alert dialog box.

## 2. Designing the Layout (`activity_main.xml`)

First, we need to set up our user interface. We'll add a button to the `activity_main.xml` file that will serve as the trigger for our alert dialog.

1.  Open `activity_main.xml` from the `res/layout` directory.
2.  Change the root layout from `ConstraintLayout` to `RelativeLayout`. This often simplifies the positioning of a single element like a button in the center.
3.  Remove any default `TextView` that might be present.
4.  Add a `Button` inside the `RelativeLayout` with the following attributes:

    ```xml
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".MainActivity">

        <Button
            android:id="@+id/showButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Show Alert Dialog"
            android:layout_centerInParent="true"/>

    </RelativeLayout>
    ```

    *   **`android:id="@+id/showButton"`**: This provides a unique identifier for the button, allowing us to reference and interact with it in our Kotlin code.
    *   **`android:layout_width="wrap_content"`** and **`android:layout_height="wrap_content"`**: These attributes set the button's dimensions to be just large enough to enclose its text content.
    *   **`android:text="Show Alert Dialog"`**: Defines the text label displayed on the button.
    *   **`android:layout_centerInParent="true"`**: This attribute centers the button horizontally and vertically within its parent `RelativeLayout`.

It's crucial to understand that a standard `AlertDialog` is not a UI widget that you directly define in an XML layout file. Unlike buttons or text views, `AlertDialog`s are programmatically constructed and displayed. While you can create custom dialogs using other widgets and inflate them from XML, a simple `AlertDialog` is handled entirely in Kotlin.

## 3. Implementing the Logic (`MainActivity.kt`)

Now, let's move to `MainActivity.kt` to write the Kotlin code that handles the button click and displays the alert dialog. To ensure clarity and maintainability, we'll break down the process into three distinct steps:

1.  Declare and initialize the button we created in the XML layout.
2.  Create a dedicated method to construct and display the alert dialog.
3.  Call this method inside the button's `OnClickListener`.

### 3.1 Step 1: Declare and Initialize the Button

In your `MainActivity.kt` file, inside the `onCreate` method, you'll declare a variable for your button and initialize it by finding its corresponding ID from the layout:

```kotlin
import android.os.Bundle
import android.widget.Button
import android.widget.Toast
import androidx.appcompat.app.AlertDialog // Import AlertDialog
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    // Declare the button as a lateinit variable
    private lateinit var showButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Initialize the button by finding its ID from the layout
        showButton = findViewById(R.id.showButton)
    }
}
```

We use `lateinit var` for `showButton` because it will be initialized later in the `onCreate` method after the layout XML file (`activity_main.xml`) has been inflated and its views are available.

### 3.2 Step 2: Create the `showAlertBox` Method

Next, we'll create a private method within the `MainActivity` class (typically outside the `onCreate` method) to encapsulate the logic for building and displaying the alert dialog. Let's name it `showAlertBox`.

```kotlin
// Inside MainActivity class, typically below the onCreate method
private fun showAlertBox() {
    // 2.1: Create an instance of AlertDialog.Builder
    // The Builder class is used to configure the properties of the dialog box.
    // 'this' refers to the current Activity context, associating the dialog with this activity.
    val builder = AlertDialog.Builder(this)

    // 2.2: Set dialog properties
    builder.setTitle("Snapchat") // Set the title of the dialog
    builder.setMessage("Do you want to uninstall Snapchat?") // Set the main message or instructions

    // 2.3: Add Positive Button (e.g., "Yes")
    // This button typically represents the primary or affirmative action.
    builder.setPositiveButton("Yes") { dialog, which ->
        // This lambda function defines the actions to perform when the "Yes" button is clicked.
        // 'dialog': Represents the AlertDialog instance itself, useful for programmatically dismissing the dialog.
        // 'which': An integer identifier for the button that was clicked (e.g., DialogInterface.BUTTON_POSITIVE).

        // Action: Display a Toast message
        Toast.makeText(this, "The app is successfully uninstalled.", Toast.LENGTH_SHORT).show()
        dialog.dismiss() // Dismiss the dialog after the action
    }

    // 2.4: Add Negative Button (e.g., "No")
    // This button typically represents a secondary or cancel action.
    builder.setNegativeButton("No") { dialog, which ->
        // This lambda function defines the actions to perform when the "No" button is clicked.
        dialog.dismiss() // In this case, simply dismiss the dialog
    }

    // 2.5: Create and Show the AlertDialog
    // builder.create() constructs the AlertDialog instance with the configured properties.
    val alertDialog: AlertDialog = builder.create()
    // alertDialog.show() displays the fully constructed dialog on the screen.
    alertDialog.show()
}
```

**Understanding the Components of `AlertDialog.Builder`:**

*   **`AlertDialog.Builder(this)`**: This line initializes a new `Builder` object. The `Builder` is essential because it provides a fluent API to configure all aspects of your dialog, such as its title, message, and buttons. Passing `this` (which refers to the `MainActivity` context) ensures the dialog is correctly linked to your current activity.
*   **`builder.setTitle("...")`**: Sets the text that appears as the title at the top of the dialog.
*   **`builder.setMessage("...")`**: Sets the main text content displayed in the body of the dialog. This is where you put your question, instruction, or information.
*   **`builder.setPositiveButton("...", { dialog, which -> ... })`**: Defines the "positive" action button for the dialog, which is usually placed on the right side.
    *   The first argument is the text displayed on the button (e.g., "Yes").
    *   The second argument is a lambda expression that serves as the `OnClickListener` for this button.
    *   Inside the lambda:
        *   `dialog`: This parameter represents the `AlertDialog` instance itself. You can use `dialog.dismiss()` to programmatically close the dialog.
        *   `which`: This integer identifies which button was clicked (`DialogInterface.BUTTON_POSITIVE` in this case), though it's often not explicitly used when handling individual buttons with separate lambdas.
    *   In our example, clicking "Yes" triggers a `Toast` message and then dismisses the dialog.
*   **`builder.setNegativeButton("...", { dialog, which -> ... })`**: Defines the "negative" action button, typically positioned on the left. Similar to the positive button, it takes text (e.g., "No") and an `OnClickListener` lambda. In our case, clicking "No" simply dismisses the dialog.
*   **`builder.create()`**: After all the desired properties and buttons have been set on the `builder` object, this method is called to construct the actual `AlertDialog` instance. It compiles all the configurations into a ready-to-display dialog.
*   **`alertDialog.show()`**: This final call makes the created `AlertDialog` visible to the user on the screen.

### 3.3 Step 3: Call the Method in On-Click Listener

The last step is to attach an `OnClickListener` to our `showButton`. This listener will then invoke our `showAlertBox` method when the button is pressed. This code should be placed inside your `onCreate` method, after the button has been initialized.

```kotlin
// Inside MainActivity class, inside the onCreate method
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_main)

    showButton = findViewById(R.id.showButton)

    // Set the OnClickListener for the button
    showButton.setOnClickListener {
        showAlertBox() // Call our custom method to display the alert dialog
    }
}
```

By calling `showAlertBox()` within the `OnClickListener`, every time the user taps the "Show Alert Dialog" button, our configured alert dialog will gracefully appear. This modular approach also means you can reuse the `showAlertBox` method anywhere else in your code where you might need to display this specific dialog.

### 3.4 Complete `MainActivity.kt` Code

For your convenience, here is the complete `MainActivity.kt` file incorporating all the steps described above:

```kotlin
import android.os.Bundle
import android.widget.Button
import android.widget.Toast
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    private lateinit var showButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        showButton = findViewById(R.id.showButton)

        showButton.setOnClickListener {
            showAlertBox()
        }
    }

    private fun showAlertBox() {
        val builder = AlertDialog.Builder(this)

        builder.setTitle("Snapchat")
        builder.setMessage("Do you want to uninstall Snapchat?")

        builder.setPositiveButton("Yes") { dialog, which ->
            Toast.makeText(this, "The app is successfully uninstalled.", Toast.LENGTH_SHORT).show()
            dialog.dismiss()
        }

        builder.setNegativeButton("No") { dialog, which ->
            dialog.dismiss()
        }

        val alertDialog: AlertDialog = builder.create()
        alertDialog.show()
    }
}
```

## 4. Testing the Application

Now, let's run your application on an Android emulator or a physical device to see the alert dialog in action:

1.  Launch the app. You should see a single button labeled "Show Alert Dialog" centered on the screen.
2.  Tap the "Show Alert Dialog" button.
3.  An alert dialog should appear. It will be titled "Snapchat" and display the message "Do you want to uninstall Snapchat?", along with two buttons: "Yes" and "No".
4.  **Test the "No" option**: Click the "No" button. The dialog should immediately disappear from the screen without any other visible action.
5.  **Test the "Yes" option**: Tap the "Show Alert Dialog" button again to bring up the dialog. This time, click the "Yes" button. You should observe a `Toast` message briefly pop up at the bottom of the screen, stating "The app is successfully uninstalled." The dialog will also disappear after this action.

This successful interaction confirms that our alert dialog is working as expected, responding appropriately based on the user's button selection.

## Conclusion

You have successfully created and implemented a basic alert dialog box in Android Studio using Kotlin. This fundamental UI component is incredibly useful for prompting users for crucial decisions, confirming actions, or delivering important information within your mobile application. Building upon this foundation, you can explore more advanced dialog features, such as integrating custom layouts, checkboxes, radio buttons, or progress indicators, to suit more complex application requirements.