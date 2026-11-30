---
topic: "Principles of Programming: Polymorphism"
lecture: "Polymorphism_default.mp4"
source: "lectures/BUCI063H7/Polymorphism_default.txt (embedded subtitles); slides checked against video frames"
---
# Polymorphism

**The question:** How can one function work correctly for an `Employee` and also for every kind of specialised employee, without checking which kind it got?

**The answer:** Write the function against the top class and call its methods. Python picks the version of the method that belongs to the actual object at run time.

> [!tip] The one idea
> You write `emp.statusReport()` once. A plain employee runs the plain version, a teaching employee runs the teaching version, and the function does not care which.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Polymorphism_default.txt). Recording: `~/Downloads/Polymorphism_default.mp4` (5 min). Captions have recognition errors ("wealth report" is `wealth_report`, "Kicillof" is Keith). Needs [[42 Inheritance]] first. Outputs were run locally.

> [!note] Not in the recordings I have
> The lecture says "just two slides ago we've seen that there are two different implementations of the status report" (00:03:25). That slide (the `statusReport` override in `TeachingEmployee`) is **not in the recordings I have**, so the override below is my own reconstruction from the output shown on the final slide.

## Part 1 — What polymorphism is (00:00:02–00:00:52)

**Plain words first:** *polymorphism* means "many forms". The same method name (`statusReport`) has several forms, one per class, and the right form is used for each object.

> [!quote] 00:00:33
> "Polymorphism is the feature of the object oriented programming that allows you to execute the most appropriate implementation of a certain method for an object of a class."

Slide: "Python allows to write code that **'magically'** works correct for an object of any specialised class. You need to know only the **top-level class**."

Caveat from the lecturer (00:00:14–00:00:33): in Python the feature is "not really so visible because the data types in Python are not enforced", but "you can also get the feel of that".

## Part 2 — The example function (00:00:54–00:03:25)

Slide (written "assuming `emp` is `Employee`, and added `getSalary(self)`"; the lecturer corrects the slide's `print` to `return` at 00:03:54):

```python
def wealth_report(emp):
    if emp.getSalary() > 25000:
        return "This person is wealthy. Here are details\n" + emp.statusReport()
    else:
        return "This person is not wealthy. Here are details\n" + emp.statusReport()
```

What the function author needs to know and not know (00:01:06–00:03:25):

| Needs to know | Does **not** need to know |
|---|---|
| `emp` is an `Employee` (at least) | how specialised `emp` really is |
| `Employee` has `getSalary()` and `statusReport()` (read the documentation) | that `statusReport` is **re-implemented** in some subclasses |

> [!quote] 00:03:12
> "We just write this code by calling the status report. But we do not need to think at the moment of writing that which of the different implementations of the status report will be used."

**Why it matters:** if you add a new subclass tomorrow, `wealth_report` needs no change. Without this you would need an `if` for every kind of employee.

## Part 3 — Same function, two objects, two different outputs (00:03:25–00:04:50)

Final slide. `paul` is a plain `Employee` (salary `25000`), `keith` a `TeachingEmployee` (salary `30000`, courses `"PoP1, PoP2"`):

```python
print(wealth_report(paul))
print(wealth_report(keith))
```
```text
This person is not wealthy. Here are details
Paul Cooper: 1111, 25000.
This person is wealthy. Here are details
Keith Mannock: 3333, 30000, Teaches PoP1, PoP2.
```

Reading it:

1. **Paul:** salary `25000` is not *greater than* `25000`, so the `else` branch ("not wealthy"). The employee's `statusReport` gives "just the name, the payroll number and the salary" (00:04:14–00:04:25).
2. **Keith:** `30000 > 25000` so "wealthy". The teaching employee's own `statusReport` gives "more details… includes also the list of taught courses" (00:04:25–00:04:50).

**One line of code, two behaviours.** The function text never changes; the object decides.

```text
wealth_report(emp)
        │  emp.statusReport()
        ▼
   which class is emp?
   ├─ Employee          → name, payroll number, salary
   └─ TeachingEmployee  → name, payroll number, salary, courses
```

**Reconstruction that reproduces the slide output** (my code; the lecture's override slide is missing):

```python
class TeachingEmployee(AcademicEmployee):
    ...
    def statusReport(self):
        return (self._name + ": " + str(self._payrollNum) + ", "
                + str(self._salary) + ", Teaches " + self._courses + ".")
```

```python
paul = Employee("Paul Cooper", 1111)
keith = TeachingEmployee("Keith Mannock", 3333)
paul.setSalary(25000)
keith.setSalary(30000)
keith.setCourses("PoP1, PoP2")
print(wealth_report(paul))
print(wealth_report(keith))
```
```text
This person is not wealthy. Here are details
Paul Cooper: 1111, 25000.
This person is wealthy. Here are details
Keith Mannock: 3333, 30000, Teaches PoP1, PoP2.
```

That matches the slide exactly. A subclass writing a method with the same name as its parent's, to replace it, is called *overriding* ([[44 Extra features of classes]] does it for `__str__`).

> [!note] Not from the lecture
> `wealth_report` works for any object that has `getSalary` and `statusReport`, even one that is not an `Employee` at all. An object with no `getSalary` fails when the function runs: `AttributeError: 'Broken' object has no attribute 'getSalary'`. That is the lecturer's "types are not enforced" caveat.
> A teaching employee that does **not** override `statusReport` falls back to the inherited one: `wealth_report(keith)` then gives `Keith Mannock: 3333, 30000.`

> [!warning] Common slips
> - Writing `print(...)` inside `wealth_report` instead of `return`; then `print(wealth_report(paul))` prints the text and then `None` (the lecturer's typo, 00:03:54).
> - Testing `> 25000` and expecting `25000` to count as wealthy: it does not.
> - Thinking `wealth_report` needs different code per subclass. That is the point it does not.
> - Confusing this with [[40 Overloading]]: overloading gives `==` or `+` a meaning for your class; polymorphism runs the right *subclass version* of a method.

## Practice

> [!note] Not from the lecture
> New questions using the lecture's ideas, with the classes from [[42 Inheritance]] and `wealth_report` above. Answers were run.

**1. In one sentence, what is polymorphism?**

> [!success]- Answer
> The most appropriate implementation of a method is run for the object you have, so one piece of code works for every specialised class.

**2. What must the author of `wealth_report` know about `emp`, and what can they ignore?**

> [!success]- Answer
> Know: it is an `Employee` with `getSalary` and `statusReport`. Ignore: how specialised it is and which version of `statusReport` it uses.

**3. Predict.**

```python
paul = Employee("Paul Cooper", 1111)
paul.setSalary(25000)
print(wealth_report(paul))
```

> [!success]- Answer
> ```text
> This person is not wealthy. Here are details
> Paul Cooper: 1111, 25000.
> ```
> `25000 > 25000` is `False`.

**4. Predict.**

```python
roger = AcademicEmployee("Roger Johnson", 2222)
roger.setSalary(25001)
print(wealth_report(roger))
```

> [!success]- Answer
> ```text
> This person is wealthy. Here are details
> Roger Johnson: 2222, 25001.
> ```
> `AcademicEmployee` does not rewrite `statusReport`, so it uses the inherited one.

**5. Why does `wealth_report(keith)` print the courses but `wealth_report(paul)` does not?**

> [!success]- Answer
> The function calls `emp.statusReport()` in both cases, but `keith` is a `TeachingEmployee`, whose `statusReport` also shows courses. `paul` is a plain `Employee`.

**6. Spot the error: the lecturer found one in the slide. What is wrong here?**

```python
def wealth_report(emp):
    if emp.getSalary() > 25000:
        print("This person is wealthy. Here are details\n" + emp.statusReport())
    else:
        print("This person is not wealthy. Here are details\n" + emp.statusReport())

print(wealth_report(paul))
```

> [!success]- Answer
> It uses `print` instead of `return`. The text is printed, then `print(wealth_report(paul))` prints `None`. Use `return` (00:03:54).

**7. Predict (a subclass with no override).**

```python
keith = TeachingEmployee("Keith Mannock", 3333)   # no statusReport written in TeachingEmployee
keith.setSalary(30000)
print(keith.statusReport())
```

> [!success]- Answer
> `Keith Mannock: 3333, 30000.` It inherits `Employee.statusReport`. (Only if `TeachingEmployee` writes its own does the courses version appear.)

**8. Fill the blank: `wealth_report(emp)` should say wealthy above 25000. What does it call to get the salary?**

> [!success]- Answer
> `emp.getSalary()`.

**9. A new class `AdminEmployee(Employee)` is added later with its own `statusReport`. Does `wealth_report` need to change?**

> [!success]- Answer
> No. It calls `emp.statusReport()` and gets whichever version the object has.

**10. Write `richest(a, b)` that returns the employee with the larger salary, using only methods from the top class.**

> [!success]- Answer
> ```python
> def richest(a, b):
>     if a.getSalary() > b.getSalary():
>         return a
>     else:
>         return b
> ```
> It uses only `getSalary`, so it works for `Employee`, `AcademicEmployee` and `TeachingEmployee` alike. (A tie returns `b`.)

## Next
[[44 Extra features of classes]]. Earlier: [[42 Inheritance]].
