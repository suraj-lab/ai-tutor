---
topic: "Principles of Programming: Inheritance"
lecture: "Inheritance_default.mp4"
source: "lectures/BUCI063H7/Inheritance_default.txt (embedded subtitles); slides checked against video frames"
---
# Inheritance

**The question:** How do I make a new class that is "like an existing class, plus a bit more" without copying the old class's code?

**The answer:** Name the existing class in brackets after the new class name, `class AcademicEmployee(Employee):`, and write only what is new. Use `super().__init__(...)` to reuse the parent's constructor.

> [!tip] The one idea
> A subclass **has everything its parent has** (variables and methods) and adds its own. Write each thing once, in the highest class that needs it.

**Source:** [timestamped embedded subtitles](../../../lectures/BUCI063H7/Inheritance_default.txt). Recording: `~/Downloads/Inheritance_default.mp4` (14 min 55 s). Captions have recognition errors ("Sellery" = salary, "Soaper" = `super`, "Dimmick" = academic). Code follows the slides; outputs were run locally.

> [!note] Not in the recordings I have
> The recording ends at 00:14:50 while discussing `setCourses`. Overriding a method in a subclass is only *used* in [[43 Polymorphism]] and [[44 Extra features of classes]]; the slide that shows it is not in the recordings.

## Part 1 — Motivation: copy-and-paste is the problem (00:00:02–00:07:15)

**The running example** (00:00:06–00:01:52): a university employee. State variables: name, payroll number, salary. The constructor takes the name and payroll number ("we assume they are known from the beginning") and sets salary to `0`; `setSalary` updates it later; `statusReport` returns one string with all three.

```python
class Employee:
    def __init__(self, nm, prl):
        self._name = nm
        self._payrollNum = prl
        self._salary = 0
    def setSalary(self, sal):
        self._salary = sal
    def getSalary(self):
        return self._salary
    def statusReport(self):
        s = self._name + ": " + str(self._payrollNum) + ", " + str(self._salary) + "."
        return s
```
(`getSalary` is added in the next lecture, [[43 Polymorphism]]. `str(...)` is mine, see the warning below.)

**An academic employee** is "just like an employee, but typically has a **department** assigned" (slide, 00:02:11–00:02:28). The straightforward way is a brand new class (00:02:43–00:03:25): add `self._department = "N/A"` in the constructor and a `setDepartment` method; `setSalary` and `statusReport` "remain the same", so they are copied.

**Why that is a problem** (00:03:31–00:03:51): "we copy and paste ninety five percent of the code of the implementation of the class employee".

It gets worse as classes multiply (00:04:03–00:07:10):

- A `TeachingEmployee` is like an academic employee plus a **list of courses**.
- An admin employee (00:05:22) would be another variant.
- Real libraries "have hundreds of classes in the hierarchy" (00:06:31, he says Java).
- **The killer** (00:06:46–00:07:10): change something in the top class and you must "go to every place where you copy this code and change it also there. And what if you forget a single place… all your hierarchy will become inconsistent".

> [!quote] 00:07:10
> "I hope that this was enough to convince you that we should not use copying. What we rather should use is the inheritance."

**The class diagram** (00:04:43–00:05:15): boxes with an arrow pointing from the more specialised class up to the more general one. An arrow means "is a particular kind of".

```text
         ┌──────────┐
         │ Employee │
         └──────────┘
              ▲   "AcademicEmployee is a kind of Employee"
         ┌──────────────────┐
         │ AcademicEmployee │
         └──────────────────┘
              ▲   "TeachingEmployee is a kind of AcademicEmployee"
         ┌──────────────────┐
         │ TeachingEmployee │
         └──────────────────┘
```

Words used (all from the lecture): **parent class / superclass** = the class above (`Employee` is the parent of `AcademicEmployee`); **subclass** = the class below, "a specialization, a particular case" of its parent (00:07:49).

## Part 2 — The syntax (00:07:15–00:10:44)

Slide, left is the original, right is the whole new class:

```python
class AcademicEmployee(Employee):
    def __init__(self, nm, prl):
        super().__init__(nm, prl)
        self._department = "N/A"
    def setDepartment(self, dept):
        self._department = dept
```

Line by line:

| Line | What it does | Time |
|---|---|---|
| `class AcademicEmployee(Employee):` | the **parent class goes in brackets** | 00:07:37–00:07:59 |
| `def __init__(self, nm, prl):` | the subclass needs its own constructor to set up all its variables | 00:07:59–00:08:23 |
| `super().__init__(nm, prl)` | "call the init method of the superclass": runs the parent's constructor, setting `_name`, `_payrollNum`, `_salary` | 00:08:35–00:09:04 |
| `self._department = "N/A"` | the one **new** variable, set here | 00:08:28–00:08:35 |
| `def setDepartment(...)` | the one **new** method | 00:09:06–00:09:22 |

> [!quote] 00:09:27
> "This is the complete implementation of the class academic employee by inheritance… there is really no duplication… We only added something when we needed to add."

**Then a third level** (slide, 00:09:49–00:10:44): name the *academic* employee as the parent.

```python
class TeachingEmployee(AcademicEmployee):
    def __init__(self, nm, prl):
        super().__init__(nm, prl)
        self._courses = "N/A"
    def setCourses(self, crss):
        self._courses = crss
```

"All the variables that are present for the academic employee will be also present for the teaching employee… also the variables that come from the class employee" (00:10:05–00:10:21). Inheritance passes down through every level.

Check it (my run):

```python
keith = TeachingEmployee("Keith Mannock", 3333)
print(keith._name, keith._department, keith._courses, keith._salary)
```
```text
Keith Mannock N/A N/A 0
```
Name and salary come from `Employee`, department from `AcademicEmployee`, courses from `TeachingEmployee`.

## Part 3 — Who can call what (00:10:44–00:14:50)

**The diagram of methods** (00:11:16–00:12:10): on each class box the lecturer draws its methods. **Red = written in that class. Yellow = not written there but present anyway, inherited from a parent** (00:11:31–00:11:54).

| Method | `Employee` | `AcademicEmployee` | `TeachingEmployee` |
|---|---|---|---|
| `setSalary`, `statusReport` | 🟥 written | 🟨 inherited | 🟨 inherited |
| `setDepartment` | — | 🟥 written | 🟨 inherited |
| `setCourses` | — | — | 🟥 written |

**Creating objects** (00:12:10–00:12:37): the constructor call looks identical for all three classes:

```python
paul  = Employee("Paul Cooper", 1111)
roger = AcademicEmployee("Roger Johnson", 2222)
keith = TeachingEmployee("Keith Mannock", 3333)
```

**Which calls work** (slides, 00:12:37–00:14:50; each result I ran):

| Call | Works? | Why (lecturer's words) |
|---|---|---|
| `paul.setSalary(25000)`, `roger…`, `keith…` | ✅ all three | defined in `Employee`, inherited down (00:12:52–00:13:08) |
| `paul.setDepartment("Computer Science")` | ❌ error | "Paul is just a simple employee… we don't [have it]" (00:13:17–00:13:41) |
| `roger.setDepartment(...)` | ✅ | academic has it (00:13:49) |
| `keith.setDepartment(...)` | ✅ | "comes from its parent class" (00:14:00–00:14:12) |
| `paul.setCourses("PoP1, PoP2")` | ❌ error | employee has no such method (00:14:12–00:14:30) |
| `roger.setCourses(...)` | ❌ error | "the academic simply doesn't have this feature" (00:14:30–00:14:42) |
| `keith.setCourses(...)` | ✅ | teaching employee has it (00:14:42–00:14:50) |

Actual error messages:

```text
paul.setDepartment('CS')   AttributeError: 'Employee' object has no attribute 'setDepartment'
paul.setCourses(...)       AttributeError: 'Employee' object has no attribute 'setCourses'
roger.setCourses(...)      AttributeError: 'AcademicEmployee' object has no attribute 'setCourses'
```

**The rule:** inheritance goes **up the arrows only**. A subclass gets its parents' things. A parent never gets its children's things.

> [!note] Not from the lecture
> `isinstance(keith, Employee)` is `True` (a teaching employee *is an* employee) but `isinstance(paul, AcademicEmployee)` is `False`. `TeachingEmployee.__mro__` shows Python's lookup order: `TeachingEmployee`, `AcademicEmployee`, `Employee`, `object`. `object` is the top class from [[44 Extra features of classes]].

> [!warning] Common slips
> - **Forgetting `super().__init__(...)`**: the parent's variables are never created. Checked: `NoSuper("a",1).statusReport()` gives `AttributeError: 'NoSuper' object has no attribute '_name'`.
> - Writing the parent in the wrong place: it goes in the **brackets after the class name**, not in the body.
> - Calling a subclass method on a parent object (`paul.setDepartment`) is an error; the arrow only points up.
> - Copying the parent's methods into the child "to be safe". That is exactly the duplication the lecture is avoiding.
> - **The slide's `statusReport`** adds `self._payrollNum` and `self._salary` straight onto text. With an integer salary that is `TypeError: can only concatenate str (not "int") to str`. Wrap numbers in `str(...)`. *Not from the lecture.*

## Practice

> [!note] Not from the lecture
> New questions using the lecture's ideas. Questions use the three classes in this note (`Employee`, `AcademicEmployee`, `TeachingEmployee`) with `paul`, `roger`, `keith` as above. All answers were run.

**1. In `class AcademicEmployee(Employee):`, which class is the parent (superclass)?**

> [!success]- Answer
> `Employee`, the name in brackets.

**2. Give one reason copy-and-paste is a bad way to make `AcademicEmployee`.**

> [!success]- Answer
> If you change `Employee` later you must change every copy too, and forgetting one leaves the hierarchy inconsistent (00:06:46–00:07:10).

**3. What does `super().__init__(nm, prl)` do?**

> [!success]- Answer
> It runs the parent class's constructor, which sets `_name`, `_payrollNum` and `_salary`, so the subclass does not repeat those lines.

**4. Predict.**

```python
roger = AcademicEmployee("Roger Johnson", 2222)
print(roger._department)
```

> [!success]- Answer
> `N/A`. The subclass constructor sets it.

**5. Predict.**

```python
roger = AcademicEmployee("Roger Johnson", 2222)
roger.setSalary(25000)
print(roger.statusReport())
```

> [!success]- Answer
> `Roger Johnson: 2222, 25000.` Neither method is written in `AcademicEmployee`; both are inherited from `Employee`.

**6. Which of these raise an error?**

```python
paul.setDepartment("CS")
roger.setDepartment("CS")
keith.setDepartment("CS")
```

> [!success]- Answer
> Only the first. `paul` is a plain `Employee`; `AcademicEmployee` and its child `TeachingEmployee` have the method.

**7. Does `roger.setCourses("PoP1")` work? Why or why not?**

> [!success]- Answer
> No: `AttributeError: 'AcademicEmployee' object has no attribute 'setCourses'`. `setCourses` is written in `TeachingEmployee`, which is *below* `AcademicEmployee`; inheritance does not go down.

**8. Predict.**

```python
keith = TeachingEmployee("Keith Mannock", 3333)
print(keith._courses, keith._department)
```

> [!success]- Answer
> `N/A N/A`. `_courses` is set by `TeachingEmployee`, `_department` by `AcademicEmployee` through `super().__init__`.

**9. Spot the error: `NoSuper` has no `super()` call. What happens on `.statusReport()`?**

```python
class NoSuper(Employee):
    def __init__(self, nm, prl):
        self._department = "N/A"

NoSuper("a", 1).statusReport()
```

> [!success]- Answer
> `AttributeError: 'NoSuper' object has no attribute '_name'`. The parent constructor never ran, so `_name` was never created.

**10. Fill the blanks: make `AdminEmployee`, a kind of `Employee` with a `_office` variable set to `"N/A"`.**

```python
class AdminEmployee(______):
    def __init__(self, nm, prl):
        ______
        self._office = "N/A"
```

> [!success]- Answer
> `class AdminEmployee(Employee):` and `super().__init__(nm, prl)`.

**11. Write `setOffice` for `AdminEmployee` and say which of the two original lines you did *not* need to write.**

> [!success]- Answer
> ```python
> def setOffice(self, off):
>     self._office = off
> ```
> You did not need to write `setSalary` or `statusReport`; `AdminEmployee` inherits both from `Employee`.

**12. Using the Part 3 table, which cells are red (written) and which yellow (inherited) for `TeachingEmployee`: `setSalary`, `setDepartment`, `setCourses`?**

> [!success]- Answer
> `setSalary` yellow (written in `Employee`), `setDepartment` yellow (written in `AcademicEmployee`), `setCourses` red (written in `TeachingEmployee`).

## Next
[[43 Polymorphism]]. Earlier: [[40 Overloading]], [[37 Constructors and self]] (the constructor that `super().__init__` calls).
