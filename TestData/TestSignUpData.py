import random

counter = 1
class TestSignUpData:

        counter = 2015

        SignUp_data_sets = [
                            {
                                "first_name": "QA",
                                "last_name": "Automation",
                                "email_address": "qa_automation+" +str(counter)+ "@hijazworld.com",
                                "date_of_birth": "01011995",
                                "enter_password": "Admin@12345",

                            },


                            {
                                "first_name": "1221232@@@@",
                                "last_name": "&^%$^&*)*",
                                "email_address": "abc" + str(random.randrange(1, 99)) + "com",
                                "date_of_birth": "01011995",
                                "enter_password": "@%%#@*@)!)#*^@(!)P@@" + str(random.randrange(1, 99999)),

                            },

                            {
                                "first_name": "hw34543@@@@",
                                "last_name": "-9HW",
                                "email_address": "abc" + str(random.randrange(1, 99)) + "com",
                                "date_of_birth": "010120000",
                                "enter_password": "ok@" + str(random.randrange(1, 99999)),

                            },

                            {
                                "first_name": "hw34543@@@@",
                                "last_name": "-9HW",
                                "email_address": "abc" + str(random.randrange(1, 99)) + ".pk",
                                "date_of_birth": "0000000000",
                                "enter_password": "ok@" + str(random.randrange(1, 99999)),

                            },

                        ]
        counter += 1

