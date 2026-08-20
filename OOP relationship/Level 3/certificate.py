class CertificateGenerator:
    def generate(self, student):
        print("Certificate generated for", student)


class Course:
    def complete_course(self):
        generator = CertificateGenerator()
        generator.generate("Ravi")


course = Course()
course.complete_course()