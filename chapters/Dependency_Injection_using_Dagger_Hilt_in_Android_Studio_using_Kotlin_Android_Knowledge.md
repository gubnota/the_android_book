# Dependency Injection using Dagger-Hilt in Android Studio using Kotlin ｜ Android Knowledge

Welcome! This chapter will guide you through the fundamentals of Dependency Injection (DI) and its practical application in Android development using Dagger and Hilt. While DI can seem daunting, we'll break it down into manageable concepts, focusing on the basics and providing clear examples.

## Understanding Dependency Injection

To grasp Dependency Injection, let's first understand the problem it solves: **tight coupling**.

Imagine a scenario in your code where multiple classes directly create instances of other classes they need to function. For example, `Class C` creates `Class A` and `Class B` internally. This makes `Class C` directly dependent on `Class A` and `Class B`. This interdependency is known as tight coupling.

**What is Tight Coupling?**
When classes are tightly coupled, changes in one class can necessitate changes in others, making the entire codebase:
*   **Difficult to manage:** Modifying a "dependent" class requires updating all "dependant" classes.
*   **Challenging to test:** To test `Class C`, you inherently also test `Class A` and `Class B`, making unit testing complex and isolated testing nearly impossible.

**The Solution: Dependency Injection**
Dependency Injection was introduced to welcome and overcome these issues. As the definition states, DI:
> "Allows the separation of object creation from their usage by making code more modular and testable."

In essence, DI makes your project **loosely coupled** and removes direct dependencies from the code. Instead of classes creating their own dependencies, these dependencies are **provided to them from external sources**. In the context of Android development, "external sources" often refer to DI frameworks like Dagger or Hilt.

Consider our example: If `Class C` needs `Class A` and `Class B`, instead of `Class C` creating them, an external entity provides instances of `Class A` and `Class B` to `Class C`. This makes `Class C` independent of how `Class A` and `Class B` are created, only needing to know how to use them.

## Types of Dependency Injection

Dependency Injection primarily comes in two forms:

1.  **Manual Dependency Injection (Manual DI)**: Where developers manually manage the creation and provision of dependencies.
2.  **Automatic Dependency Injection (Automatic DI)**: Where frameworks or libraries handle the dependency graph and object creation automatically.

Let's delve deeper into each type.

## Manual Dependency Injection

In manual DI, you explicitly create and pass objects without relying on any external libraries or frameworks. While straightforward for small projects, it quickly becomes cumbersome as your application grows.

Manual DI typically comes in two flavors:

### Constructor Injection

With constructor injection, dependencies are passed into a class through its constructor. This makes it clear what dependencies a class needs upon instantiation.

```kotlin
// Example of a dependency
class ClassA {
    fun startClassA() { /* ... */ }
}

// Class C receives ClassA as a constructor parameter
class ClassC(private val classA: ClassA) {
    fun startClassC() {
        classA.startClassA()
    }
}

// Usage in MainActivity
fun main() {
    val classAInstance = ClassA()
    val classCInstance = ClassC(classAInstance)
    classCInstance.startClassC()
}
```

### Field Injection

In field injection (also known as Setter Injection or Property Injection), dependencies are set on public fields (or properties) of a class *after* the class has been instantiated. In Kotlin, this often involves using `lateinit var`.

```kotlin
// Example of a dependency
class ClassA {
    fun startClassA() { /* ... */ }
}

// Class C has a lateinit property for ClassA
class ClassC {
    lateinit var classA: ClassA // Dependency will be initialized later

    fun startClassC() {
        classA.startClassA()
    }
}

// Usage in MainActivity
fun main() {
    val classCInstance = ClassC()
    classCInstance.classA = ClassA() // Manually injecting the dependency
    classCInstance.startClassC()
}
```

**Why Manual DI is Less Recommended**
While simple to understand, manual DI can lead to a lot of boilerplate code, especially in large projects with many interdependencies. For instance, if `ClassA` itself has dependencies, you'd have to manually create and pass those before creating `ClassA`, leading to a deep chain of manual instantiations. This is where automatic DI frameworks shine.

## Automatic Dependency Injection

Automatic DI frameworks significantly reduce the boilerplate associated with managing dependencies. They automate the creation and provision of objects, making your code cleaner, more maintainable, and easier to test. In Android, the most prominent tools for automatic DI are Dagger and Hilt.

### Dagger

Dagger is a compile-time dependency injection framework. It generates the same factory-like code that you would manually write, but it does so automatically. The key advantage of Dagger is that it creates an internal **graph of objects** that it can refer to, ensuring efficient and correct instance provision.

**Why Dagger?**
Imagine a project with hundreds or even thousands of classes, many of them having complex dependencies. Manually managing these dependencies becomes a nightmare. Dagger comes into the picture by automating this process, ensuring that dependencies are correctly created and provided wherever needed.

**Key Dagger Annotations**
Dagger uses a set of annotations to understand how to build its dependency graph:

*   **`@Inject`**: Used on a **constructor**, **field**, or **method** to indicate that a dependency is requested. When applied to a constructor, Dagger knows how to create an instance of that class.
    *   `@Inject constructor()`: Marks a constructor that Dagger should use to create instances of the class.
    *   `@Inject var myField: MyClass`: Marks a field where Dagger should inject a dependency.
    *   `@Inject fun doSomething(dep: Dependency)`: Marks a method where Dagger should provide parameters as dependencies.
*   **`@Module`**: Used on a class that constructs objects and provides dependencies that Dagger cannot construct directly (e.g., interfaces, third-party libraries, or complex objects requiring context).
*   **`@Provides`**: Used on methods within a `@Module` class. These methods tell Dagger how to create and provide an instance of a specific type.
*   **`@Component`**: Used on an interface. A component acts as a bridge between modules and the injected classes. It defines the "root" of the dependency graph and exposes methods to obtain instances of your desired types.
*   **`@Singleton`**: A standard JSR-330 annotation used to indicate that only a single instance of a dependency object should be created throughout the application's lifecycle.

### Hilt

Hilt is built on top of Dagger and provides a standard way to implement Dagger DI in Android applications. It significantly reduces the boilerplate code often associated with Dagger by automatically providing pre-configured components and scopes for common Android lifecycle classes (e.g., Activities, Fragments, Services).

**Why Hilt?**
While Dagger is powerful, it requires a considerable amount of setup and boilerplate code to integrate into an Android application (e.g., manually defining components for different scopes). Hilt simplifies this by:
*   **Generating boilerplate**: It automatically generates much of the Dagger setup code for you.
*   **Providing standard components**: It provides predefined components for various Android lifecycle scopes (e.g., `ApplicationComponent`, `ActivityRetainedComponent`, `ActivityComponent`, `FragmentComponent`), making it easier to manage dependencies with the correct lifecycle.
*   **Managing lifecycle**: Hilt ties the lifecycle of injected objects to the lifecycle of the corresponding Android components.

Essentially, Hilt makes Dagger easier to use in Android. While you can use Dagger alone, the general recommendation for Android development is to use Dagger with Hilt for a more streamlined experience. This chapter will primarily focus on Dagger for foundational understanding, but know that Hilt builds upon these concepts.

## Practical Example: Implementing DI in Android

Let's walk through a simple Android project demonstrating the evolution from no DI to using Dagger.

### Project Overview

Our example project will involve three classes: `Class A`, `Class B`, and `Class C`.
*   `Class C` depends on `Class A` and `Class B`. This means to use `Class A` and `Class B`'s functionality, `Class C` currently needs to create instances of them.
*   **Goal**: We will use Dagger to remove this tight coupling, so `Class C` receives `Class A` and `Class B` as dependencies instead of creating them.

We'll demonstrate this evolution through four cases:

1.  **Case 1: Without Dependency Injection**
2.  **Case 2: Manual Field Injection**
3.  **Case 3: Manual Constructor Injection**
4.  **Case 4: Using Dagger**

### Initial Setup: Base Classes

Let's start by creating our three basic Kotlin classes: `ClassA`, `ClassB`, and `ClassC`.

**Class A (ClassA.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassA {
    fun startClassA() {
        Log.d("DI_TAG", "Class A started")
    }
}
```

**Class B (ClassB.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassB {
    fun startClassB() {
        Log.d("DI_TAG", "Class B started")
    }
}
```

**Class C (ClassC.kt):**
Initially, `Class C` will create instances of `Class A` and `Class B` internally, demonstrating tight coupling.

```kotlin
package com.example.di_example

import android.util.Log

class ClassC {
    // Class C is creating its own dependencies (tight coupling)
    private val classA = ClassA()
    private val classB = ClassB()

    fun startClassC() {
        classA.startClassA()
        classB.startClassB()
        Log.d("DI_TAG", "Class C started")
    }
}
```

**MainActivity.kt:**
This will be our entry point.

```kotlin
package com.example.di_example

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Initial setup - Class C creates its own dependencies
        val classC = ClassC()
        classC.startClassC()
    }
}
```

If you run this, the Logcat will show:
```
D/DI_TAG: Class A started
D/DI_TAG: Class B started
D/DI_TAG: Class C started
```
This confirms our basic setup works. Now, let's refactor for DI.

---

### Case 1: Without Dependency Injection (Our Current State)

As described above, `Class C` directly instantiates `Class A` and `Class B`.
*   **`ClassC.kt`:**
    ```kotlin
    // ...
    private val classA = ClassA() // tightly coupled
    private val classB = ClassB() // tightly coupled
    // ...
    ```
*   **`MainActivity.kt`:**
    ```kotlin
    // ...
    val classC = ClassC() // No dependencies passed, Class C creates them
    classC.startClassC()
    // ...
    ```
This approach is simple for this small example, but as discussed, it leads to tightly coupled and difficult-to-test code in larger applications.

---

### Case 2: Manual Field Injection

In this case, `Class C` will declare `Class A` and `Class B` as `lateinit var` properties, and `MainActivity` will be responsible for injecting these dependencies.

**Class C (ClassC.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassC {
    // Dependencies declared as lateinit properties
    lateinit var classA: ClassA
    lateinit var classB: ClassB

    fun startClassC() {
        classA.startClassA()
        classB.startClassB()
        Log.d("DI_TAG", "Class C started")
    }
}
```

**MainActivity.kt:**
```kotlin
package com.example.di_example

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Manual Field Injection
        val classC = ClassC()
        classC.classA = ClassA() // Manually injecting ClassA
        classC.classB = ClassB() // Manually injecting ClassB
        classC.startClassC()
    }
}
```
Here, `Class C` no longer creates `Class A` and `Class B` itself. Instead, `MainActivity` (acting as an "external source") provides them. While this reduces `Class C`'s direct responsibility for creation, `MainActivity` now has more setup code, and for many dependencies, this can still become verbose.

---

### Case 3: Manual Constructor Injection

This is generally considered a better form of manual DI as it ensures dependencies are available right when the object is constructed.

**Class C (ClassC.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassC(
    private val classA: ClassA, // Dependencies provided via constructor
    private val classB: ClassB
) {
    fun startClassC() {
        classA.startClassA()
        classB.startClassB()
        Log.d("DI_TAG", "Class C started")
    }
}
```

**MainActivity.kt:**
```kotlin
package com.example.di_example

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Manual Constructor Injection
        val classA = ClassA()
        val classB = ClassB()
        val classC = ClassC(classA, classB) // Pass dependencies to constructor
        classC.startClassC()
    }
}
```
This approach is cleaner than field injection as it ensures `Class C` is always instantiated with its required dependencies. However, `MainActivity` still has the burden of creating `Class A` and `Class B` instances and passing them. If `Class A` or `Class B` also had dependencies, `MainActivity`'s role would grow even more complex.

---

### Case 4: Using Dagger

Now, let's automate this process using Dagger.

#### 4.1. Gradle Dependencies

First, add the necessary Dagger dependencies to your `app/build.gradle` file. Also, ensure the `kotlin-kapt` plugin is applied at the top of the file, as Dagger uses annotation processing.

**`build.gradle (Project)`:**
```gradle
buildscript {
    ext {
        // ... (other versions)
        dagger_version = '2.48.1' // Or the latest stable version
    }
    dependencies {
        // ...
        classpath "org.jetbrains.kotlin:kotlin-gradle-plugin:1.8.0" // Ensure your Kotlin version
        classpath "com.google.dagger:hilt-android-gradle-plugin:$dagger_version" // Hilt plugin for project-level setup
    }
}
```

**`app/build.gradle`:**
```gradle
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
    id 'kotlin-kapt' // Apply the KAPT plugin for annotation processing
    id 'com.google.dagger.hilt.android' // Apply the Hilt Android plugin (needed for Hilt, also works for Dagger setup)
}

android {
    compileSdk 34 // Or your target SDK
    defaultConfig {
        // ...
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    kotlinOptions {
        jvmTarget = '1.8'
    }
}

dependencies {
    // ... (existing dependencies)

    // Dagger Core
    implementation "com.google.dagger:dagger:$dagger_version"
    kapt "com.google.dagger:dagger-compiler:$dagger_version"

    // Dagger Android (Optional, but often useful for Activity/Fragment injection)
    // If you explicitly use Dagger-Android modules or Injector:
    // implementation "com.google.dagger:dagger-android:$dagger_version"
    // kapt "com.google.dagger:dagger-android-processor:$dagger_version"

    // If you plan to use Hilt later (recommended for Android):
    implementation "com.google.dagger:hilt-android:$dagger_version"
    kapt "com.google.dagger:hilt-compiler:$dagger_version"
}
```
After adding these, **Sync Project with Gradle Files**.

#### 4.2. Applying `@Inject` Annotations

Now, we'll tell Dagger which constructors it should use to create instances of our classes. For this particular example, to demonstrate the use of `@Module` and `@Provides` clearly, we will *not* add `@Inject constructor()` to `ClassA` and `ClassB` initially. Instead, we'll let the module handle their provision. `Class C` will, however, use `@Inject constructor()` as it relies on Dagger to provide its dependencies.

**Class A (ClassA.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassA { // No @Inject constructor here, will be provided by module
    fun startClassA() {
        Log.d("DI_TAG", "Class A started from module")
    }
}
```

**Class B (ClassB.kt):**
```kotlin
package com.example.di_example

import android.util.Log

class ClassB { // No @Inject constructor here, will be provided by module
    fun startClassB() {
        Log.d("DI_TAG", "Class B started from module")
    }
}
```

**Class C (ClassC.kt):**
`Class C` gets an `@Inject` constructor, and its dependencies (`Class A` and `Class B`) are now constructor parameters. Dagger will automatically provide them using the configured module.

```kotlin
package com.example.di_example

import android.util.Log
import javax.inject.Inject // Import from javax.inject

class ClassC @Inject constructor(
    private val classA: ClassA, // Dagger will provide ClassA
    private val classB: ClassB  // Dagger will provide ClassB
) {
    fun startClassC() {
        classA.startClassA()
        classB.startClassB()
        Log.d("DI_TAG", "Class C started")
    }
}
```
At this point, Dagger knows how to create `Class C` but needs to know how to create `Class A` and `Class B`. That's where modules come in.

#### 4.3. Creating a Module Object (`@Module`, `@Provides`)

For cases where Dagger cannot directly construct a class (e.g., if it's an interface, an external library class, or requires specific configuration), we use `@Module` and `@Provides`. In our modified example, `Class A` and `Class B` no longer have `@Inject constructor()`, so a module is necessary to tell Dagger how to create them.

Create a new Kotlin `object` (or class) called `ClassABModule.kt`.

**ClassABModule.kt:**
```kotlin
package com.example.di_example

import dagger.Module
import dagger.Provides
import javax.inject.Singleton // Optional: if you want ClassA and ClassB to be singletons

@Module // This class provides dependencies
object ClassABModule { // Using 'object' for a singleton module instance

    @Provides // This method provides an instance of ClassA
    // @Singleton // Uncomment if ClassA should be a singleton
    fun provideClassA(): ClassA {
        return ClassA()
    }

    @Provides // This method provides an instance of ClassB
    // @Singleton // Uncomment if ClassB should be a singleton
    fun provideClassB(): ClassB {
        return ClassB()
    }
}
```
Now, Dagger knows how to get instances of `ClassA` and `ClassB` by calling these methods in `ClassABModule`.

#### 4.4. Creating a Component Interface (`@Component`)

A Dagger Component is an interface that acts as the bridge between modules (which *provide* dependencies) and the classes that *request* them (`@Inject`). We'll create a component for `Class C`, as it's the class that depends on others and needs its dependencies provided.

Create a new Kotlin `interface` called `ClassCComponent.kt`.

**ClassCComponent.kt:**
```kotlin
package com.example.di_example

import dagger.Component
import javax.inject.Singleton // Standard JSR-330 annotation for singleton scope

@Singleton // This component will be a singleton, meaning only one instance of the component itself will exist
@Component(modules = [ClassABModule::class]) // Link to our module that provides ClassA and ClassB
interface ClassCComponent {
    // This method tells Dagger that we want an instance of ClassC.
    // Dagger will find ClassC's @Inject constructor and provide its dependencies.
    fun getClassCInstance(): ClassC
}
```
*   `@Component(modules = [ClassABModule::class])`: This tells Dagger that this component should use `ClassABModule` to fulfill any dependencies declared within it.
*   `fun getClassCInstance(): ClassC`: This method is an entry point. When you call this, Dagger will build a `Class C` instance, automatically providing `Class A` and `Class B` to its constructor using the specified module.

#### 4.5. Integrating into MainActivity

Finally, we use the Dagger-generated component in our `MainActivity`.

First, **Rebuild Project** (Build > Rebuild Project) or **Make Project** (Build > Make Project). This step is crucial because Dagger generates the necessary factory code at compile time. After a successful build, you'll see a `DaggerClassCComponent` class (or similar) in your `app/build/generated/source/kapt/debug/` directory. This is the "factory type class" we mentioned earlier.

**MainActivity.kt:**
```kotlin
package com.example.di_example

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Using Dagger to get ClassC instance
        // DaggerClassCComponent is generated by Dagger at compile time
        val classCComponent = DaggerClassCComponent.create()
        // Dagger provides ClassC with its dependencies (ClassA and ClassB)
        val classC = classCComponent.getClassCInstance() 

        classC.startClassC()
    }
}
```
If you run the app, the Logcat output will be:
```
D/DI_TAG: Class A started from module
D/DI_TAG: Class B started from module
D/DI_TAG: Class C started
```
The key difference is *how* `Class C` received `Class A` and `Class B`. Dagger handled the object creation and provision entirely. `MainActivity` only needs to interact with the Dagger component, significantly simplifying its role.

### Benefits and Conclusion

While Dagger might seem like an initial overhead with its annotations, modules, and components, its advantages become overwhelmingly clear as your project scales:

*   **Improved Code Organization**: Dependencies are explicitly declared and managed, making it easier to understand how components fit together.
*   **Enhanced Maintainability**: Changes to how a dependency is created (e.g., switching from a local database to a network API) only require changes in the module, not in every class that consumes that dependency.
*   **Superior Testability**: Classes can be easily tested in isolation by providing mock or fake dependencies during unit tests, as they no longer create their own dependencies.

It's like investing time in building a robust foundation for a house; it might take longer initially, but it ensures the entire structure is stable, easy to maintain, and can be expanded upon in the future. Dagger, and especially Hilt in Android, provides that stable foundation for managing your application's dependencies efficiently and cleanly.