# main.py
from infrastructure.student_repository import StudentRepository
from usecases.student_usecase import StudentUseCase
from presentation.views.student_view import StudentView
from presentation.controllers.student_controller import StudentController

def main():
    # 1. Initialize Infrastructure (Cloud REST API Repository)
    api_url = "https://6b0d812e895470b8a16063b5.mockapi.io/students"
    repo = StudentRepository(base_url=api_url)

    # 2. Initialize Use Case
    usecase = StudentUseCase(repo)

    # 3. Initialize Presentation (View & Controller)
    view = StudentView()
    controller = StudentController(usecase, view)

    # 4. Load Initial Data & Run
    controller.load_students()
    view.mainloop()

if __name__ == "__main__":
    main()