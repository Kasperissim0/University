# Eclipse IDE Setup & Architecture Guide (PLC Homework)

This document describes the Eclipse IDE architecture, configuration files, and troubleshooting steps for the University PLC coursework repository.

---

## 1. Project Architecture

The repository is structured as a **single root Java project (`plc`)** that houses multiple assignment modules (`ass1`, `ass2`, etc.) as direct source folders.

```text
plc/                             <-- Root Eclipse Project
├── .project                     <-- Java nature & builder
├── .classpath                   <-- Defines ass1, ass2 as source folders
├── bin/                         <-- Auto-hidden compiled bytecode
├── ass1/                        <-- Source folder for Assignment 1
│   ├── Article.java             <-- Default package (no package declaration)
│   ├── ArticleCLI.java          <-- Entry point
│   ├── ArticleDAO.java
│   ├── ArticleManagement.java
│   ├── Book.java
│   ├── DVD.java
│   └── SerializedArticleDAO.java
├── ass2/                        <-- Source folder for Assignment 2
│   ├── BridgeGUI.java           <-- Entry point
│   ├── Car.java
│   ├── CarWindow.java
│   ├── CarWorld.java
│   ├── TrafficController.java
│   ├── TrafficControllerEmpty.java
│   ├── TrafficRegistrar.java
│   ├── TrafficRegistrarEmpty.java
│   ├── Vehicle.java
│   └── image/                   <-- Assets (bluecar.gif, bridge.gif, redcar.gif)
└── ass3/                        <-- Assignment 3 (Rust)
```

---

## 2. Configuration Files

### A. `.project` (`plc/.project`)
Must contain the Java nature and Java builder:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<projectDescription>
	<name>plc</name>
	<comment></comment>
	<projects>
	</projects>
	<buildSpec>
		<buildCommand>
			<name>org.eclipse.jdt.core.javabuilder</name>
			<arguments>
			</arguments>
		</buildCommand>
	</buildSpec>
	<natures>
		<nature>org.eclipse.jdt.core.javanature</nature>
	</natures>
</projectDescription>
```

### B. `.classpath` (`plc/.classpath`)
Defines each assignment folder directly as a source folder and sets `bin` as the output path:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<classpath>
	<classpathentry kind="con" path="org.eclipse.jdt.launching.JRE_CONTAINER/org.eclipse.jdt.internal.debug.ui.launcher.StandardVMType/JavaSE-21">
		<attributes>
			<attribute name="module" value="true"/>
		</attributes>
	</classpathentry>
	<classpathentry kind="src" path="ass1"/>
	<classpathentry kind="src" path="ass2"/>
	<classpathentry kind="output" path="bin"/>
</classpath>
```

> **Why this layout works:**
> 1. Setting `path="ass1"` and `path="ass2"` makes each folder the **root of its source path**. All `.java` files inside use the **default package** with 0 errors.
> 2. Files and assets (`image/`) sit directly inside `ass2` without an unnecessary `src/` wrapper, preventing Eclipse from splitting `ass2` into two separate tree nodes.
> 3. Setting `path="bin"` as the output path tells Eclipse to **automatically hide `bin/`** from the Package Explorer.
> 4. Subfolders (`ass1/`, `ass2/`) must **never** contain their own `.project` or `.classpath` files; having nested project files inside a parent project triggers resource locking conflicts in Eclipse.

---

## 3. Launch Configurations

* **Assignment 1 (`ArticleCLI`)**:
  * Main Class: `ArticleCLI`
  * Project: `plc`
* **Assignment 2 (`BridgeGUI`)**:
  * Main Class: `BridgeGUI`
  * Project: `plc`
  * Working Directory: `${workspace_loc:plc/ass2}` *(required so `CarWorld` finds `image/`)*
* **PR2 (`A_Main`)**:
  * Main Class: `a12429280.A_Main`
  * Project: `HogwartsLegacyPR2`

---

## 4. Native Filesystem Refresh Setting

To prevent Eclipse from holding stale in-memory folder structures when files are modified outside the IDE, native filesystem refresh is enabled in:
`.metadata/.plugins/org.eclipse.core.runtime/.settings/org.eclipse.core.resources.prefs`
```properties
refresh.enabled=true
refresh.lightweight.enabled=true
```

---

## 5. Troubleshooting Common Issues

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `The declared package "" does not match the expected package "ass1"` | `.classpath` has `path=""` (the root) as a source folder instead of `path="ass1"`. | Update `plc/.classpath` so each assignment has its own `<classpathentry kind="src" path="assX"/>`. |
| `ass2` is split into `ass2/src` and `ass2` in Package Explorer | `path="ass2/src"` was used in `.classpath`. | Flatten `ass2` so `.java` files are directly in `ass2/` and set `path="ass2"` in `.classpath`. |
| `ClassNotFoundException: ass1.ArticleCLI` | Eclipse is running an old cached launch configuration created before `package ass1;` was removed. | Right-click `ArticleCLI.java` ➔ **Run As** ➔ **Java Application**, or delete the old configuration in **Run** ➔ **Run Configurations...**. |
| `Invalid project specified` | Launch configuration specifies a project name not imported into the workspace (e.g. `homework` instead of `plc`). | Update the project name in **Run Configurations** to `plc`. |
| `Finder Error -50` on a folder | macOS Finder was viewing a folder that was moved or deleted from underneath it. | Navigate out of the folder and back in, or relaunch Finder via `killall Finder`. |
| Changes on disk do not show in Eclipse | Eclipse has not polled the filesystem yet. | Click on `plc` in Package Explorer and press **`F5`** (Refresh). |
