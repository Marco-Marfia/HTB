# Resourcehub Core

As soon as the challenge starts, we open the provided IP in the browser and we can see the source code and, by clicking on view in the top right corner, the running application
![source code](./images/1_1-source-code.png)\
![web site page](./images/1_2-web-site.png)

On the website we immediately notice a form to upload files, and in the source code, in the routes.js file, there is the endpoint that is called to upload the files to the server
![uplaod form](./images/2_1-form-upload.png)
![upload function](./images/2_2-functions-files.png)

Looking at the first part of this function, we see that it uses the formidable library to handle file uploads and creates an instance specifying the folder where the files will be saved, temporarily in this case, and that the extension of the uploaded files will be kept. Then it uses the parse() function to separate the text fields from the file fields and, since it always returns an array of files, only the first one is taken

![first part of the function](./images/3-first-part.png)

In the second part it takes the original file name, builds the path where it will be saved and, with the renameSync() function, moves it from the path where formidable saved it to the one chosen by the developer

![second part of the function](./images/4-second-part.png)

This function doesn't sanitize the input at all, so we can change the file name with Burp Suite, adding '../', and write to another folder

![burp suite](./images/5-first-file.png)

Going to the URL \<ip>/challenge/js/\<file name>, we see our file, so we know we can write to folders other than the one chosen by the developers

![uploaded file](./images/6-uploaded-file.png)

If we wanted to keep the original file name and patch this code, we should use the basename() function which, given a path, returns only its last part, in our case the file name. This way, even if we pass '../../file.txt', this function only takes 'file.txt'

![patch](./images/7-patch.png)
