"""Demonstrate inheritance, super(), and method overriding."""


class Person:
    """Store information shared by people in this example."""

    def __init__(self, name: str, age: int) -> None:
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if age <= 0:
            raise ValueError("Age must be greater than zero.")

        self.name = name
        self.age = age

    def introduce(self) -> str:
        return f"Hello, my name is {self.name} and I am {self.age} years old."


class Student(Person):
    """Represent a student who inherits common person information."""

    def __init__(self, name: str, age: int, student_id: str) -> None:
        super().__init__(name, age)
        if not student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        self.student_id = student_id

    def introduce(self) -> str:
        return f"{super().introduce()} My student ID is {self.student_id}."


class Teacher(Person):
    """Represent a teacher with an additional subject."""

    def __init__(self, name: str, age: int, subject: str) -> None:
        super().__init__(name, age)
        if not subject.strip():
            raise ValueError("Subject cannot be empty.")
        self.subject = subject

    def introduce(self) -> str:
        return f"{super().introduce()} I teach {self.subject}."


def main() -> None:
    people: list[Person] = [
        Student("Nadia", 20, "STU-101"),
        Teacher("Mr. Karim", 35, "Computer Science"),
    ]

    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()
