import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestAddButton(BaseTest):

    @property
    def registration_form(self):
        return self.page.locator(".modal-content")

    def fill_all_fields(self, first_name="", last_name="", email="", age="", salary="", department=""):
        self.fill_field("firstName", first_name)
        self.fill_field("lastName", last_name)
        self.fill_field("userEmail", email)
        self.fill_field("age", age)
        self.fill_field("salary", salary)
        self.fill_field("department", department)
    
    def verify_row_exist(self, row_index: int, test_data: Dict[str, str]) -> bool:
        table_rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
        row = table_rows.nth(row_index)
        cells = row.locator(".rt-td")
        
        return (cells.nth(0).text_content().strip() == test_data["firstName"] and
                cells.nth(1).text_content().strip() == test_data["lastName"] and
                cells.nth(2).text_content().strip() == test_data["age"] and
                cells.nth(3).text_content().strip() == test_data["userEmail"] and
                cells.nth(4).text_content().strip() == test_data["salary"] and
                cells.nth(5).text_content().strip() == test_data["department"])
        
    def verify_registration_form_visible_and_close(self) -> bool:
        try:
            expect(self.registration_form).to_be_visible()
            close_button = self.page.locator(".close, [aria-label='Close'], button:has-text('×')")
            close_button.click()
            expect(self.registration_form).not_to_be_visible()
            return True
        except Exception:
            return False

    def test_01_add_button_visible(self):
        expect(self.add_button).to_be_visible()

    def test_02_add_button_clickable(self):
        expect(self.add_button).to_be_enabled()
        self.add_button.click()
        modal = self.page.locator(".modal-content")
        expect(modal).to_be_visible()

    def test_03_existance_of_fields_in_modal_form(self):
        self.add_button.click()
        field_ids = ["firstName", "lastName", "userEmail", "age", "salary", "department"]
        for field_id in field_ids:
            field = self.page.locator(f"#{field_id}")
            expect(field).to_be_visible()

    def test_04_empty_first_name(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_05_empty_last_name(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="",
            email="name@example.com",
            age="19",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_06_email_without_special_symbol(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="nameexample.com",
            age="19",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_07_empty_email(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="",
            age="19",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_08_space_email(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email=" ",
            age="19",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_09_empty_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_10_space_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age=" ",
            salary="50000",
            department="1"
        )  
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_11_incorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="-1",
            salary="50000",
            department="1"
        )    
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_12_incorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="abc",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_13_incorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="?@!",
            salary="50000",
            department="1"
        ) 
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count

    def test_14_incorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="1.5",
            salary="50000",
            department="1"
        )
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count
    
    def test_15_incorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_button.click()
        self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="1,5",
            salary="50000",
            department="1"
        )  
        self.submit_button.click()
        assert self.verify_registration_form_visible_and_close()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count
   
    def test_16_empty_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_17_space_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary=" ",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_18_incorrect_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="-1",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_19_incorrect_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="abc",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_20_incorrect_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="1.5",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_21_incorrect_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="1,5",
            department="1"
        )
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count

    def test_22_empty_department(self):
          initial_rows_count = self.count_non_empty_rows()
          self.add_button.click()
          self.fill_all_fields(
            first_name="Maria",
            last_name="Mokeeva",
            email="name@example.com",
            age="19",
            salary="50000",
            department=""
        ) 
          self.submit_button.click()
          assert self.verify_registration_form_visible_and_close()
          final_rows_count = self.count_non_empty_rows()

          assert final_rows_count == initial_rows_count

    def test_23_add_valid_information(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        expect(self.registration_form).not_to_be_visible()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count + 1
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_24_add_same_rows(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        expect(self.registration_form).not_to_be_visible()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        expect(self.registration_form).not_to_be_visible()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == 2
        
        new_row_found_1 = self.verify_row_exist(0, self.DEFAULT_DATA)
        new_row_found_2 = self.verify_row_exist(1, self.DEFAULT_DATA)
        assert (new_row_found_1 and new_row_found_2)
    
    def test_25_min_age(self):
        initial_rows_count = self.count_non_empty_rows()
        test_data = {
            "firstName": "Мария",
            "lastName": "Мокеева", 
            "userEmail": "maria@example.com",
            "age": "0",
            "salary": "50000",
            "department": "IT"
        }
        self.add_new_row_with_data(test_data)
        expect(self.registration_form).not_to_be_visible()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count + 1
        assert self.verify_row_exist(initial_rows_count, test_data)

    def test_26_max_age(self):
        initial_rows_count = self.count_non_empty_rows()
        test_data = {
            "firstName": "Мария",
            "lastName": "Мокеева", 
            "userEmail": "maria@example.com",
            "age": "99",
            "salary": "50000",
            "department": "IT"
        }
        self.add_new_row_with_data(test_data)
        expect(self.registration_form).not_to_be_visible()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == initial_rows_count + 1
        assert self.verify_row_exist(initial_rows_count, test_data)

    def test_27_min_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          test_data = {
              "firstName": "Мария",
              "lastName": "Мокеева", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "0",
              "department": "IT"
          }
          self.add_new_row_with_data(test_data)
          expect(self.registration_form).not_to_be_visible()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count + 1   
          assert self.verify_row_exist(initial_rows_count, test_data)


    def test_28_max_salary(self):
          initial_rows_count = self.count_non_empty_rows()
          test_data = {
              "firstName": "Мария",
              "lastName": "Мокеева", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "9999999999",
              "department": "IT"
          }
          self.add_new_row_with_data(test_data)
          expect(self.registration_form).not_to_be_visible()
          final_rows_count = self.count_non_empty_rows()
          assert final_rows_count == initial_rows_count + 1
          assert self.verify_row_exist(initial_rows_count, test_data)