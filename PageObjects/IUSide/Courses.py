from selenium.webdriver.common.by import By



class Courses:


    def __init__(self, driver):
        self.driver = driver


    topcoursesallbtn  = (By.XPATH, "(//button[contains(., 'ALL')])[2]")
    enrollcoursebtn4 = (By.XPATH, "(//span[contains(text(),'ENROLL NOW')])[1]")
    enrollcoursebtn3 = (By.XPATH, "(//span[contains(text(),'ENROLL NOW')])[2]")

    enrollcoursebuybtn = (By.XPATH, "//button[contains(text(), 'Add to cart')]")
    courselecturenotesselectall = (By.XPATH, "(//span[@class='checkbox-button__control'])[1]")
    courseaddtocartbtn = (By.XPATH, "//button[contains(., 'Add to cart')]")
    placeorderbtn = (By.XPATH, "//button[contains(., 'Place order')]")
    cartclose = (By.XPATH, "(//span[@aria-label='Close icon'])[1]")
    overallprogressbtn = (By.XPATH, "//span[contains(.,'OVERALL PROGRESS')]")
    testlessons = (By.XPATH, "(//div[@class='col']//h4[contains(@class, 'text-center')])")
    coursequiz = (By.XPATH, "//button[contains(@class,'rounded-btn')]")
    takequiz = (By.XPATH, "(//button[contains(@class,'rounded-pill')])[last()]")
    selectanswer = (By.XPATH, "//span[contains(.,'Pasta')]")

    submitanswer = (By.XPATH, "//button[contains(.,'Submit Answer')]")

    nextlecturebtn = (By.XPATH, "//button[contains(.,'NEXT LECTURE')]")




    def top_courses_all_btn(self):
        return self.driver.find_element(*Courses.topcoursesallbtn)


    def enroll_courses_btn_4(self):
        return self.driver.find_element(*Courses.enrollcoursebtn4)


    def enroll_courses_btn_3(self):
        return self.driver.find_element(*Courses.enrollcoursebtn3)


    def enroll_course_buy_btn(self):
        return self.driver.find_element(*Courses.enrollcoursebuybtn)

    def course_lecture_notes_select_all(self):
        return self.driver.find_element(*Courses.courselecturenotesselectall)


    def course_add_to_cart_btn(self):
        return self.driver.find_element(*Courses.courseaddtocartbtn)

    def course_place_order_btn(self):
        return self.driver.find_element(*Courses.placeorderbtn)

    def overall_progress(self):
        return self.driver.find_elements(*Courses.overallprogressbtn)

    def test_lessons(self):
        return self.driver.find_elements(*Courses.testlessons)

    def cart_close(self):
        return self.driver.find_element(*Courses.cartclose)

    def couse_quiz(self):
        return self.driver.find_element(*Courses.coursequiz)

    def take_quiz(self):
        return self.driver.find_element(*Courses.takequiz)

    def select_answer(self):
        return self.driver.find_element(*Courses.selectanswer)

    def submit_answer(self):
        return self.driver.find_element(*Courses.submitanswer)

    def next_lecture_btn(self):
        return self.driver.find_element(*Courses.nextlecturebtn)