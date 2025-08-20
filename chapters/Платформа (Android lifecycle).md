# Платформа (Android lifecycle)

---

Understanding the lifecycle of various Android components is fundamental to building robust and predictable applications. The Android operating system manages the lifecycle of application components, and it's crucial for developers to hook into this lifecycle to manage resources, save and restore state, and provide a seamless user experience. This chapter will delve into the lifecycle methods of key Android components, complete with Kotlin examples.

## Activity lifecycle

An `Activity` is a single, focused thing that the user can do. Almost all activities interact with the user, so the `Activity` class takes care of creating a window for you in which you can place your UI. The activity lifecycle is a series of states an activity can be in during its entire lifetime, from when it's first created to when it's destroyed.

The primary lifecycle methods include:

- `onCreate()`: This is the first callback and is called when the activity is first created. This is where you should do all of your normal static set up: create views, bind data to lists, etc. This method also provides you with a `Bundle` containing the activity's previously frozen state, if there was one.
- `onStart()`: Called when the activity is becoming visible to the user. This is followed by `onResume()` if the activity comes to the foreground, or `onStop()` if it becomes hidden.
- `onResume()`: Called when the activity will start interacting with the user. At this point, your activity is at the top of the activity stack, with user input going to it.
- `onPause()`: Called when the system is about to start resuming a previous activity. This is typically used to commit unsaved changes to persistent data, stop animations and other things that may be consuming CPU, etc.
- `onStop()`: Called when the activity is no longer visible to the user. This may happen because it is being destroyed, or because another activity has been resumed and is covering it.
- `onRestart()`: Called after your activity has been stopped, prior to it being started again.
- `onDestroy()`: The final call you receive before your activity is destroyed. This can happen either because the activity is finishing (someone called `finish()` on it), or because the system is temporarily destroying this instance of the activity to save space.

### Применение: инициализация, сохранение состояния. (Application: Initialization, Saving State.)

A crucial aspect of the activity lifecycle is saving and restoring its state. When an activity is destroyed due to a configuration change (like screen rotation), you can restore its state using the `onSaveInstanceState()` and `onRestoreInstanceState()` methods or, more commonly, within `onCreate()`.

**Kotlin Example:**

```kotlin
import android.os.Bundle
import android.util.Log
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        Log.d("Lifecycle", "onCreate called")

        if (savedInstanceState != null) {
            val savedData = savedInstanceState.getString("my_key")
            Log.d("Lifecycle", "Restored data: $savedData")
        }
    }

    override fun onStart() {
        super.onStart()
        Log.d("Lifecycle", "onStart called")
    }

    override fun onResume() {
        super.onResume()
        Log.d("Lifecycle", "onResume called")
    }

    override fun onPause() {
        super.onPause()
        Log.d("Lifecycle", "onPause called")
    }

    override fun onStop() {
        super.onStop()
        Log.d("Lifecycle", "onStop called")
    }

    override fun onRestart() {
        super.onRestart()
        Log.d("Lifecycle", "onRestart called")
    }

    override fun onDestroy() {
        super.onDestroy()
        Log.d("Lifecycle", "onDestroy called")
    }

    override fun onSaveInstanceState(outState: Bundle) {
        super.onSaveInstanceState(outState)
        outState.putString("my_key", "some data to save")
        Log.d("Lifecycle", "onSaveInstanceState called")
    }

    override fun onRestoreInstanceState(savedInstanceState: Bundle) {
        super.onRestoreInstanceState(savedInstanceState)
        val restoredData = savedInstanceState.getString("my_key")
        Log.d("Lifecycle", "onRestoreInstanceState called with data: $restoredData")
    }
}
```

## Fragment lifecycle

A `Fragment` represents a reusable portion of your app's UI. A fragment defines and manages its own layout, has its own lifecycle, and can handle its own input events. Fragments cannot live on their own—they must be hosted by an activity or another fragment. The fragment's lifecycle is directly affected by the host activity's lifecycle.

### Отличия: onAttach, onCreateView, onViewCreated. (Differences: onAttach, onCreateView, onViewCreated.)

The fragment lifecycle includes all the activity lifecycle callbacks, but also has a few extra ones to manage its UI and attachment to the host activity.

- `onAttach()`: Called when the fragment has been associated with the activity.
- `onCreateView()`: The system calls this when it's time for the fragment to draw its user interface for the first time. To draw a UI for your fragment, you must return a `View` from this method.
- `onViewCreated()`: This is called after `onCreateView()` when the fragment's view hierarchy has been created.
- `onDestroyView()`: Called when the view previously created by `onCreateView()` has been detached from the fragment.
- `onDetach()`: Called when the fragment is being disassociated from the activity.

### Работа с view отличается от activity. (Working with the view is different from an activity.)

Unlike activities, a fragment's view can be created and destroyed multiple times while the fragment instance itself remains in memory. This is why it's important to separate view initialization code (in `onCreateView` and `onViewCreated`) from data management code (in `onCreate` or `onAttach`).

**Kotlin Example:**

```kotlin
import android.content.Context
import android.os.Bundle
import android.util.Log
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import androidx.fragment.app.Fragment

class MyFragment : Fragment() {

    override fun onAttach(context: Context) {
        super.onAttach(context)
        Log.d("FragmentLifecycle", "onAttach called")
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        Log.d("FragmentLifecycle", "onCreate called")
    }

    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        Log.d("FragmentLifecycle", "onCreateView called")
        // Inflate the layout for this fragment
        return inflater.inflate(R.layout.fragment_my, container, false)
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        Log.d("FragmentLifecycle", "onViewCreated called")
        // Initialize views here
    }

    override fun onStart() {
        super.onStart()
        Log.d("FragmentLifecycle", "onStart called")
    }

    override fun onResume() {
        super.onResume()
        Log.d("FragmentLifecycle", "onResume called")
    }

    override fun onPause() {
        super.onPause()
        Log.d("FragmentLifecycle", "onPause called")
    }

    override fun onStop() {
        super.onStop()
        Log.d("FragmentLifecycle", "onStop called")
    }

    override fun onDestroyView() {
        super.onDestroyView()
        Log.d("FragmentLifecycle", "onDestroyView called")
        // Clean up view-related resources here
    }

    override fun onDestroy() {
        super.onDestroy()
        Log.d("FragmentLifecycle", "onDestroy called")
    }

    override fun onDetach() {
        super.onDetach()
        Log.d("FragmentLifecycle", "onDetach called")
    }
}
```

## Jetpack Compose Lifecycle

Jetpack Compose is a modern declarative UI toolkit for Android. Composables have a simpler lifecycle compared to traditional Android Views. The lifecycle of a composable is defined by three main events: entering the Composition, getting recomposed 0 or more times, and leaving the Composition.

- **Entering the Composition:** This happens when Jetpack Compose runs the composable functions for the first time and builds a UI tree.
- **Recomposition:** When the state that a composable depends on changes, Compose re-invokes the composable function to update the UI. This is a smart process that only updates the affected composables.
- **Leaving the Composition:** This occurs when a composable is no longer part of the UI tree, for example, when it's removed due to a conditional statement.

To handle side effects and interact with the Android lifecycle from within a composable, you can use `Lifecycle Effects` like `LaunchedEffect`, `DisposableEffect`, and `LifecycleEventEffect`.

**Kotlin Example:**

````kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.platform.LocalLifecycleOwner
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleEventObserver
import androidx.lifecycle.LifecycleOwner

@Composable
fun MyComposable(lifecycleOwner: LifecycleOwner = LocalLifecycleOwner.current) {
    // LaunchedEffect will run its block when the composable enters the composition
    // and will be cancelled when it leaves.
    LaunchedEffect(Unit) {
        // Perform some one-time initialization
    }

    // DisposableEffect is useful for cleaning up resources.
    // The onDispose block is called when the composable leaves the composition.
    DisposableEffect(lifecycleOwner) {
        val observer = LifecycleEventObserver { _, event ->
            if (event == Lifecycle.Event.ON_START) {
                // Do something on ON_START
            } else if (event == Lifecycle.Event.ON_STOP) {
                // Do something on ON_STOP
            }
        }

        lifecycleOwner.lifecycle.addObserver(observer)

        onDispose {
            lifecycleOwner.lifecycle.removeObserver(observer)
        }
    }
}```

## ViewModel lifecycle

A `ViewModel` is designed to store and manage UI-related data in a lifecycle-conscious way. The `ViewModel` class allows data to survive configuration changes such as screen rotations.

### Живёт дольше activity/fragment. (Lives longer than the activity/fragment.)

A `ViewModel` is scoped to a `ViewModelStoreOwner` (like an `Activity` or `Fragment`). It remains in memory as long as its scope is alive. For an activity, this is until it is finished. For a fragment, this is until it is detached.

### Пример: сохраняет state после поворота. (Example: saves state after rotation.)

When a configuration change occurs that destroys and recreates the UI controller (like an activity), the associated `ViewModel` is not destroyed. The new instance of the UI controller will be connected to the existing `ViewModel`.

The `onCleared()` method is called when the `ViewModel` is no longer used and will be destroyed. This is a good place to clean up any resources, like canceling coroutines or clearing subscriptions.

**Kotlin Example:**

```kotlin
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

class MyViewModel : ViewModel() {

    private var counter = 0

    fun getCounter(): Int {
        return counter
    }

    fun incrementCounter() {
        counter++
    }

    // This method is called when the ViewModel is no longer used and will be destroyed.
    override fun onCleared() {
        super.onCleared()
        // Clean up resources here.
    }

    fun doSomeWork() {
        viewModelScope.launch {
            // This coroutine will be automatically canceled when the ViewModel is cleared.
        }
    }
}

// In your Activity or Fragment
// val viewModel: MyViewModel by viewModels()
````

## Service

A `Service` is an application component that can perform long-running operations in the background, and it does not provide a user interface.

### Foreground vs Background.

- **Background Service:** A service that runs in the background. Android has restrictions on these services to conserve battery.
- **Foreground Service:** A service that the user is actively aware of. These services must display a `Notification`. Foreground services continue to run even when the user isn't interacting with the app.

### onStartCommand, onDestroy.

The lifecycle of a service has two main paths:

1.  **Started Service:** A service is "started" when an application component (like an activity) calls `startService()`. The service runs in the background indefinitely, even if the component that started it is destroyed. Key callbacks are:

    - `onStartCommand()`: The system invokes this method by calling `startService()` and passing an `Intent`. This is where the service performs its work.
    - `onDestroy()`: The system invokes this method when the service is no longer used and is being destroyed.

2.  **Bound Service:** A service is "bound" when an application component binds to it by calling `bindService()`. A bound service offers a client-server interface that allows components to interact with the service, send requests, get results, and even do so across processes with interprocess communication (IPC). Key callbacks are `onBind()`, `onUnbind()`, and `onRebind()`.

**Kotlin Example for a Foreground Service:**

```kotlin
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.Service
import android.content.Intent
import android.os.Build
import android.os.IBinder
import androidx.core.app.NotificationCompat

class MyForegroundService : Service() {

    private val CHANNEL_ID = "ForegroundServiceChannel"

    override fun onCreate() {
        super.onCreate()
        createNotificationChannel()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val notification = createNotification()
        startForeground(1, notification)

        // Perform long-running task here

        return START_NOT_STICKY
    }

    override fun onBind(intent: Intent?): IBinder? {
        return null
    }



    override fun onDestroy() {
        super.onDestroy()
    }

    private fun createNotificationChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val serviceChannel = NotificationChannel(
                CHANNEL_ID,
                "Foreground Service Channel",
                NotificationManager.IMPORTANCE_DEFAULT
            )
            val manager = getSystemService(NotificationManager::class.java)
            manager.createNotificationChannel(serviceChannel)
        }
    }

    private fun createNotification(): Notification {
        return NotificationCompat.Builder(this, CHANNEL_ID)
            .setContentTitle("Foreground Service")
            .setContentText("Service is running in the foreground")
            .setSmallIcon(R.drawable.ic_notification)
            .build()
    }
}
```

## Deep links

Deep links are URIs that take users directly to specific content within your app. When a user clicks a deep link, the Android system opens your app to the designated destination.

The lifecycle methods of the target `Activity` are called in the same way as if the user had launched the app from the home screen. The `Intent` that started the activity will contain the deep link URI, which you can retrieve in `onCreate()` or `onStart()` to determine what content to display.

**Example of handling a deep link in an Activity:**

```kotlin
// In AndroidManifest.xml within the <activity> tag:
/*
<intent-filter>
    <action android:name="android.intent.action.VIEW" />
    <category android:name="android.intent.category.DEFAULT" />
    <category android:name="android.intent.category.BROWSABLE" />
    <data
        android:scheme="https"
        android:host="www.example.com"
        android:pathPrefix="/products" />
</intent-filter>
*/

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity

class ProductActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_product)

        handleIntent(intent)
    }

    override fun onNewIntent(intent: Intent?) {
        super.onNewIntent(intent)
        intent?.let { handleIntent(it) }
    }

    private fun handleIntent(intent: Intent) {
        val appLinkAction: String? = intent.action
        val appLinkData: Uri? = intent.data

        if (Intent.ACTION_VIEW == appLinkAction && appLinkData != null) {
            val productId = appLinkData.lastPathSegment
            // Load and display product details based on productId
        }
    }
}

```

It's important to also override `onNewIntent()` because if the activity is already running in the background when the deep link is clicked, a new instance of the activity will not be created. Instead, `onNewIntent()` will be called on the existing instance.

## CoroutineScope

Structured concurrency in Kotlin coroutines relies on `CoroutineScope`. In Android, we have lifecycle-aware coroutine scopes that automatically cancel any running coroutines when their corresponding lifecycle is destroyed.

- `viewModelScope`: This is a `CoroutineScope` tied to a `ViewModel`. Any coroutine launched in this scope is automatically canceled if the `ViewModel` is cleared.
- `lifecycleScope`: This is a `CoroutineScope` tied to a `Lifecycle` object. It's available in `Activity` and `Fragment` classes. Coroutines launched in `lifecycleScope` are canceled when the lifecycle is destroyed.

**Kotlin Example:**

```kotlin
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.launch

class MyActivity : AppCompatActivity() {
    // ...
    fun fetchData() {
        lifecycleScope.launch {
            // This coroutine will be canceled when the activity is destroyed.
        }
    }
}
```

By leveraging these lifecycle-aware scopes, you can write safer and more efficient asynchronous code that avoids memory leaks and unnecessary work.
