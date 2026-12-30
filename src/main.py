from GoogleDriveController import GoogleDrive


if __name__ == "__main__":
    with GoogleDrive("test.txt") as drive:
        drive.write("Hello World", mode="w")