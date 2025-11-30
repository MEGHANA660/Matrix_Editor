import numpy as np

class MatrixEditor:
    def __init__(self):
        self.matrix = None

    def create_matrix(self):
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))

        print("Choose input method:")
        print("1. Manual input")
        print("2. Random values")

        choice = input("Enter choice: ")

        if choice == "1":
            self.matrix = np.zeros((rows, cols), dtype=int)
            print("Enter matrix values:")
            for i in range(rows):
                for j in range(cols):
                    self.matrix[i][j] = int(input(f"Value at ({i},{j}): "))
        else:
            self.matrix = np.random.randint(1, 10, (rows, cols))

        print("\nMatrix created:")
        print(self.matrix)

    def update_value(self):
        if self.matrix is None:
            print("No matrix found! Create one first.")
            return

        r = int(input("Row index: "))
        c = int(input("Column index: "))
        val = int(input("New value: "))

        self.matrix[r][c] = val
        print("Updated matrix:")
        print(self.matrix)

    def transpose_matrix(self):
        if self.matrix is None:
            print("No matrix found!")
            return
        self.matrix = self.matrix.T
        print("Transposed matrix:")
        print(self.matrix)

    def reshape_matrix(self):
        if self.matrix is None:
            print("No matrix found!")
            return
        rows = int(input("Enter new rows: "))
        cols = int(input("Enter new columns: "))
        try:
            self.matrix = self.matrix.reshape((rows, cols))
            print("Reshaped matrix:")
            print(self.matrix)
        except:
            print("Invalid reshape — total elements mismatch!")

    def save_matrix(self):
        if self.matrix is None:
            print("No matrix to save!")
            return
        np.save("matrix_saved.npy", self.matrix)
        print("Matrix saved successfully!")

    def load_matrix(self):
        try:
            self.matrix = np.load("matrix_saved.npy")
            print("Matrix loaded:")
            print(self.matrix)
        except:
            print("No saved matrix found!")

    def menu(self):
        while True:
            print("\n------ MATRIX EDITOR ------")
            print("1. Create Matrix")
            print("2. Update Value")
            print("3. Transpose Matrix")
            print("4. Reshape Matrix")
            print("5. Save Matrix")
            print("6. Load Matrix")
            print("7. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.create_matrix()
            elif choice == "2":
                self.update_value()
            elif choice == "3":
                self.transpose_matrix()
            elif choice == "4":
                self.reshape_matrix()
            elif choice == "5":
                self.save_matrix()
            elif choice == "6":
                self.load_matrix()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Try again.")


editor = MatrixEditor()
editor.menu()
