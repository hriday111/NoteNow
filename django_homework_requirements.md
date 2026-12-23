# Web Application Assignment Requirements
 
## General Rules
| Category | Rule |
|---|---|
| **Maximum score** | The total score for the assignment cannot exceed **60 points** including any additional (bonus) points |
| **Passing requirements** | To pass the assignment, student must obtain **at least 50% of the total available points** and **meet all the requirements specified in table below (Passing requirements thresholds)**|
| **Additional points** | Up to **9** additional points can be gained|
| **Assigmnment review**| Students must attend the scheduled assignment review and answer questions about their work. Depending on student's performance final result may be reduced to **0 points**. Failure to attend results in **0 points**.It will take place during last week of January 2027 (exact date to be confirmed). |
| **Topic** | Students have to choose on of the available topics or propose their own (to be agreed with lab instructor). Topic registration will b available on LEON form **10.12.2026 to 20.12.2026**|  
| **Working mode** | The assignment must be completed individually. |
| **Github Repository** | Share repository link by **20.12.2026**. If there is a preference to make repo private, add `aleksandra.novak.stud@pw.edu.pl` as a collaborator. The commit history must not be manipulated in any way through the whole project (including force-push)|
| **Version control** | Commits must be made regularly - at least 10 meaningful commits representing progress in development (e.g. each feature). First implementation progress (e.g. database models) must be comitted and pushed by **31.12.2026**. Failue to comply with these rules or excessive reliance on AI (e.g. pushing most of the app within 3 days) may result in  **reduction of final score, potentially leading to 0 points for the assignment**|
|**Running application** | App must run on another hardware without the need for modification of the source code - it cannot depend on IDE settings, local paths or some other hard-coded values. A `requirements.txt` file and clear setup instructions in `README.md` are required. Failue to comply with these rules may result in  **reduction of final score, potentially leading to 0 points for the assignment** |
|**Submition deadline**| Exact date yet to be confirmed - it will be up to few days before assigmnment review, so last week of January 2027|
|**Late submission**| Late submission may result in  **reduction of final score, potentially leading to 0 points for the assignment**|
|**AI usage**| App must be your own work, meaning AI tools can be used as help not as main generating tool. Student must have full understanding of submitted code. Additionally, it has to be clearly stated where and how AI tools were used. Failue to comply with these rules may result in **reduction of final score, potentially leading to 0 points for the assignment**|

Failue to comply with rules provided in this document may result in  **reduction of final score, potentially leading to 0 points for the assignment** depending on the severity of the violation.

### Passing requirements thresholds
To pass the assignment, students must obtain **at least 50% of the total available points** (30/60pts) and meet all the requirements specified (they sum to 29 pts):

| Category | Passing threshold [%]| Points |
|---|---|---|
|**Core**| 60% | 12/20|
|**Users**| 40%| 4/10|
|**Data Processing & Forms**|50%| 4/8|
|**Forms Validation**|50%| 3/6|
|**Design UI/UX**|30%| 3/10|
|**REST API and Website (combined)**|-|3 in total (3/6)|


## Basic implementation rules
The application must be implemented using **Django** or an equivalent web framework.

If Django is used, the following requirements apply:
- The built-in Django authentication system (`django.contrib.auth`) must be used for user management, including registration, login, access control, and password reset.
- Custom user-related functionality must be built on top of the built-in authentication mechanisms.
- For REST API functionality, the application must use Django **REST Framework (DRF)**.
- API endpoints must be implemented using standard DRF views or viewsets and serializers and return data in JSON format as presented during class
- Usage of pre-made applications and applying some adjustment changes  is prohibited 
- Usage of Django built-in functionalities is recommended 

The code should be readable, well structured, and logically organized, following the principle of separation of responsibilities.

The use of alternative frameworks or libraries must provide **equivalent functionality** and follow comparable best practices regarding security, structure, and maintainability. Consult any changes with lab instructor.


## Core (20 points)
The first three requirements (concerning views, models, and templates) must apply to the **core functionality of the application**, not to Django’s built-in user authentication or user management features. 

It means that components related to login, logout, registration, the default `User` model, user listing pages etc. **will not be counted** towards fullfillment of these requirements.
 
The required views, models, and templates should be based on the application’s specific logic (e.g. products, bookings, etc.).
 
Each element must represent meaningful application logic and serve a real purpose within the application. Trivial or artificial elements (e.g. views returning only a simple HTTP response without functionality) will not be counted.

| Requirement (at least)| Description | Max points|
|---|---|---|
|**4 views**| The application must provide at least four independent functionalities, each exposed through a separate view (URL). Their purpose should be logical and clear. | 4 * 2pts|
|**3 models (with relations e.g. foreign keys)**|The application must include at least three custom-designed models that are related to each other. **Built-in framework models will not be counted toward this requirement.** The models have to define meaningful relationships between data entities as well as represent data related to application's purpose.| 3 * 2pts|
|**3 templates (with inheritance _(extends)_ and inclusion _(include)_) – custom made**|The application must have at least three custom HTML templates. Templates inheritance (e.g. a shared base layout) and inclusion template fragments must be used to avoid code duplication.| 3 * 2pts|
 
---
 
## Users (10 points)
Form fields must be logically designed. Meaningless, artificial, or non-functional fields will not be accepted.
Use Django built-in authentificaiton.

| Requirement | Description | Max points |
|---|---|---|
|**App allows users to create an account**| The application should provide user registration through a form and securely store user passwords| 2.5 pts | 
| **App allows user login**|Users must be able to log in, and user sessions should be properly managed| 2.5 pts|
|**App restricts access to protected resources to logged-in users only**|Access to some private resources must be available only to authenticated users. Attempt of unauthorized access should result in a redirect to the login page or some  access-denied message.| 2.5pts |
 |**App allows password reset (using a "mock" email mechanism)**|The application must support password reset by generating a one-time reset link sent via email. A mock email mechanism (for example, output to the console) must be used so that the functionality can be tested.| 2.5pts|
  
---
  
## Data Processing & Forms (8 points)
Forms required for this section must relate to the application’s core functionality (e.g. adding products, editing bookings, etc.), not with user authentication (section **Users**).
Forms used for login, logout, registration, password reset, or any other authentication-related purpose will not be counted towards fullfillment of these requirements.
 
Form fields must be logically designed and properly validated. Meaningless, artificial, or non-functional fields will not be accepted.

| Requirement | Description | Max points |
|---|---|---|
|**App has a form with at least 4 different types of fields**| Four different types e.g. text, number, calendar password | 2 pts | 
| **App allows saving and modifying records via custom web views**| App allows data from forms to be saved do database   existing records to be edited (update). These must be custom views - the built-in Django admin panel alone is not sufficient!| 2 pts|
|**App has a view for displaying saved records**|Saved data is can be dispalyed in a clear and usable way (e.g. list of available bikes to rent)| 2pts |
 |**Properly configured admin (built-in Django) panel allowing data modification**|The admin panel has to allow viewing and editing of the application’s custom models (at least 2) in a clear and usable way.| 2pts|

---

## Design & UI/UX (10 points)
Design points are not awarded automatically. Pre-made (ready) templates are not permitted!
Styles must be placed in separate CSS files and served as static assets. 

### Responsive Design with Media Queries (2pts)
The design must be adapted to **at least two screen resolutions (e.g. desktop and smartphone)** using media queries. This requires layout adjustments not only simple automatic scaling. On smaller screens, all elements should remain readable, functional, and easy to use. Generally, no horizontal scrolling should occur.
 
### The application is aesthetically pleasing and follows well-established design guidelines 
The application has to be aesthetically pleasing and follow well-established design guidelines. The use of ready-made, fully built page templates is prohibited. Inspiration from design principles such as layout grids, consistent spacing, proper heading hierarchy, sufficient contrast, coherent color palettes, clear button states, and readable forms is encouraged.
 
Evaluation focuses on:
- overall responsiveness
- consistent color palette (recommended 60-30-10 rule as it is quite easy and simple)
- appropriate use of responsive units (`%`, `rem`/`em`, `vw`/`vh` instead of fixed `px`),
- consistent spacing (margins and padding),
- readability (typography, line length, contrast),
- visual consistency of components (buttons, forms, messages).
 
---
## Forms validation (6 points)
Forms must be validated. Validation must be applied to all fields whenever it makes logical sense to validate them, especially required fields.

| Requirement | Description | Max points |
|---|---|---|
|**Frontend validation  (JavaScript) **| Client-side validation must be implemented using JavaScript (not just HTML validation) to provide feedback before form submission to the server.| 2 pts | 
|**Backend validation**|Submitted data must be validated on server-side (independently from frontend validation). When invalid, data should be prevented from being saved to the database.|2.5pts|
|**Backend validation message**|Backend (server-side) validation errors must be displayed to the user when frontend validation is bypassed/disabled or not implemented|1.5pts|

---
## REST API returning data in JSON (4 points)
The application must expose **at least two** REST API endpoints for **at least two models**, following the tutorial given during lab classes. The API must return data in JSON and represent real functionalities of the application. The **REST Framework (DRF)** must be used.

---
## Website (2 points)
 The page uses JavaScript in addition to form validation rules checked on the client side
JavaScript must provide real interactive or dynamic functionality.
 
---


## Additional Points
The total score for the assignment cannot exceed **60 points**, including any additional (bonus) points.

### Unit / Integration Tests (2 points)
The application may receive additional points for automated backend tests, including unit and/or integration tests. **A minimum of 30% coverage of the backend code is required.**
 
### Use of AJAX Technology (2 points)
The page should use AJAX to exchange data with the server dynamically without reloading the entire page. This typically involves fetching data from API endpoints and updating parts of the view, such as lists, object status, or action results. The communication must be asynchronous and genuinely based on data returned by the backend.

## Envirenment config (2 points)
Create `.env` file, which will include sensitvie and envirenment settings (`SECRET_KEY`, `DEBUG`, and database configuration). It must not be comitted to repository and configuration template should be provided. The `settings.py` has to obtained mentioned data from file.

## Docker (3 points)
The app runs in Docker following the approach from lab class. The `Dockerfile` and `docker-compose.yml` must  be added to repository. App can be run by single command `docker compose up`