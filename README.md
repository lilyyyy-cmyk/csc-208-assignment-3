# Campus Simulator: GUI (Tkinter)

In this assignment, you will build a graphical user interface (GUI) for the campus registration system you began in HW2. Instead of interacting with your program through a text-based menu, users will now interact with it through windows, buttons, lists, and dialogs.

The core object model you built previously (Student, Course, and Registrar classes) should remain largely unchanged. If you did not get full credit on the previous assignment, then you may update them to get them working. The purpose of this assignment is to practice connecting an interface to existing program logic, not rewriting that logic.

A major theme of this assignment is separation of concerns. Your classes should continue to manage data and enforce rules, while your Tkinter code is responsible for displaying information and responding to user actions. The GUI should call methods on the Registrar, not duplicate enrollment logic itself.

This assignment will strengthen your understanding of event-driven programming, widget layout, and how graphical interfaces manage application state.

The goal of this assignment is to practice:

* building basic graphical interfaces with Tkinter
* responding to user events (button clicks)
* displaying program state in a GUI
* reusing existing classes behind a new interface
* organizing GUI code clearly 

---

### Overall Structure

Your program must include:

* The Student, Course, and Registrar classes from HW2
* A Tkinter-based interface created in main.py
* A single Registrar instance that the GUI interacts with

You should not rewrite your model classes to make the GUI work. The original tests from HW 2 are included to ensure that those classes continue to work. The GUI should call Registrar methods rather than duplicating enrollment logic. There are no additional tests for the GUI - we will grade those manually based on the criteria outlined here. You are not expected to write automated tests for the GUI itself.

> Note, to make it easier to work with, you can use the Registrar class methods (hard-coded in Python) to preload it with Students and Courses, and even enroll Students in courses. This helps you test the GUI without having to go through the same steps over and over again. 

### Required Interface Features

Your GUI must allow the user to:

* View all students in the system
* View all courses in the system
* Add a new student
* Add a new course
* Enroll a student in a course
* Drop a student from a course

All of these actions must be implemented by calling methods on the Registrar object.

Your interface should:
* Use Tkinter widgets appropriately (Frame, Button, Label, Listbox, Entry)
* Use layout managers correctly (pack, grid, or a combination, but probably not place)
* Update displayed information when the underlying data changes
* Handle errors raised by the Registrar object with an appropriate message to the user (e.g., an error message). You should not suppress or silently ignore these errors. 

Your program should be event-driven: Buttons trigger actions via callback functions and the program runs until the window is closed.

### What I'm Looking For

* Correct use of Tkinter widgets and layout managers
* Clean separation between GUI code and program logic
* Proper use of Registrar methods for enrollment and removal
* A GUI that reflects the current state of the system accurately
* Code that is readable, organized, and reasonably structured

## Getting Started

A good way to begin is to sketch your interface layout on paper. Decide:

* where students and courses will be displayed
* how selections will be made
* which buttons will trigger which Registrar actions

Start by displaying the lists of students and courses.  Finally, add buttons that modify the system and refresh the display. For example, if a Student is added, it should pop up in the list of students.


### Additional Resources

If you're looking for something that is not covered in the notes, slides, or textbook, you can always try to use the documentation for tkinter [available online](https://docs.python.org/3/library/tkinter.html). It covers most things you could think to do with a tkinter GUI. 

---

## Extra Credit: Selection-Based Views

A bonus feature of this assignment is that the GUI could allow selection-based inspection of data.

To earn extra credit, your interface must support both of the following:

* Selecting a course and viewing the list of students enrolled in that course
* Selecting a student and viewing the list of courses that student is enrolled in

How this is displayed is up to you (for example, using Listbox widgets), but the information shown must update based on the current selection.

**If you attempt this extra credit please notify us in the Canvas submission message.** 