"""Demonstrate classes, objects, constructors, and instance attributes."""


class Student:
    """Represent a student enrolled in a course."""

    def __init__(self, name: str, age: int, course: str) -> None:
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        if age <= 0:
            raise ValueError("Age must be greater than zero.")
        if not course.strip():
            raise ValueError("Course name cannot be empty.")

        self.name = name
        self.age = age
        self.course = course

    def introduce(self) -> str:
        """Return a short introduction for this student."""
        return (
            f"My name is {self.name}. I am {self.age} years old "
            f"and I am learning {self.course}."
        )

    def __str__(self) -> str:
        return f"Student(name={self.name!r}, age={self.age}, course={self.course!r})"


def main() -> None:
    student_one = Student("Ayesha", 21, "Python Programming")
    student_two = Student("Rahim", 23, "Artificial Intelligence")

    print(student_one.introduce())
    print(student_two.introduce())
    print("\nObject representation:")
    print(student_one)


if __name__ == "__main__":
    main()
