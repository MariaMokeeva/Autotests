import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestEditButton(BaseTest):
    
    def fill_form_with_data(self, initial_rows_count: int, test_data: Dict[str, str]):
        self.edit_buttons.nth(initial_rows_count).click()
        for field, value in test_data.items():
            self.fill_field(field, value)
        self.submit_button.click()    
    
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
      
    def verify_modal_visible_and_close(self) -> bool:
        try:
            modal = self.page.locator(".modal-content")
            expect(modal).to_be_visible()
            close_button = self.page.locator(".close, [aria-label='Close'], button:has-text('×')")
            close_button.click()
            expect(modal).not_to_be_visible()
            return True
        except Exception:
            return False

    
    def test_01_edit_button_visible(self):
        rows_count = self.count_non_empty_rows()
        expect(self.edit_buttons).to_have_count(rows_count)
        for i in range(rows_count):
          expect(self.edit_buttons.nth(i)).to_be_visible()
          
    def test_02_edit_button_clickable(self):
      rows_count = self.count_non_empty_rows()
      if rows_count != 0:
        expect(self.edit_buttons.first).to_be_enabled()
        if rows_count >= 3:
          middle_index = rows_count // 2
          expect(self.edit_buttons.nth(middle_index)).to_be_enabled()
        expect(self.edit_buttons.last).to_be_enabled()
        
    def test_03_edit_button_correct(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.edit_buttons.nth(initial_rows_count).click()
        modal = self.page.locator(".modal-content")
        expect(modal).to_be_visible()
        
        expect(modal.locator("#firstName")).to_have_value("Мария")
        expect(modal.locator("#lastName")).to_have_value("Мокеева")
        expect(modal.locator("#userEmail")).to_have_value("maria@example.com")
        expect(modal.locator("#age")).to_have_value("19")
        expect(modal.locator("#salary")).to_have_value("500000")
        expect(modal.locator("#department")).to_have_value("IT")

    def test_04_check_non_edited_data(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.edit_buttons.nth(initial_rows_count).click()
        self.submit_button.click()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_05_edit_data(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
        "firstName": "Анна",
        "lastName": "Иванова", 
        "userEmail": "anna@example.com",
        "age": "25",
        "salary": "750000",
        "department": "QA"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_row_exist(initial_rows_count, new_data)
        
    def test_06_inсorrect_first_name(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "",
              "lastName": "Мокеева", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "500000",
              "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
    
    def test_07_inсorrect_last_name(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "Мария",
              "lastName": "", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "500000",
              "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_08_inсorrect_email(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "Мария",
              "lastName": "", 
              "userEmail": "mariaexample.com",
              "age": "19",
              "salary": "500000",
              "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_09_inсorrect_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "Мария",
              "lastName": "", 
              "userEmail": "maria@example.com",
              "age": "-1",
              "salary": "500000",
              "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_10_inсorrect_salary(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "Мария",
              "lastName": "", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "-1",
              "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_11_incorrect_department(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
              "firstName": "Мария",
              "lastName": "", 
              "userEmail": "maria@example.com",
              "age": "19",
              "salary": "500000",
              "department": ""
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_modal_visible_and_close()
        assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
        
    def test_12_edit_cancel_by_click_outside(self):
      initial_rows_count = self.count_non_empty_rows()
      self.add_new_row_with_data(self.DEFAULT_DATA)
      self.edit_buttons.nth(initial_rows_count).click()
      new_data = {
          "firstName": "Вика",
          "lastName": "Юрьева", 
          "userEmail": "vika@example.com",
          "age": "25",
          "salary": "30000",
          "department": "2"
      }
      for field, value in new_data.items():
          self.fill_field(field, value)
      modal = self.page.locator(".modal-content")
      modal_box = modal.bounding_box()
      self.page.mouse.click(modal_box["x"] - 50, modal_box["y"] + 50)
      expect(modal).not_to_be_visible()
      assert self.verify_row_exist(initial_rows_count, self.DEFAULT_DATA)
      assert not self.verify_row_exist(initial_rows_count, new_data)
      
    def test_13_min_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
        "firstName": "Мария",
        "lastName": "Мокеева", 
        "userEmail": "maria@example.com",
        "age": "0",
        "salary": "500000",
        "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_row_exist(initial_rows_count, new_data)
        
    def test_14_max_age(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
        "firstName": "Мария",
        "lastName": "Мокеева", 
        "userEmail": "maria@example.com",
        "age": "99",
        "salary": "500000",
        "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_row_exist(initial_rows_count, new_data)
        
    def test_15_min_salary(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
        "firstName": "Мария",
        "lastName": "Мокеева", 
        "userEmail": "maria@example.com",
        "age": "19",
        "salary": "0",
        "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_row_exist(initial_rows_count, new_data)
    
    def test_16_max_salary(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        new_data = {
        "firstName": "Мария",
        "lastName": "Мокеева", 
        "userEmail": "maria@example.com",
        "age": "19",
        "salary": "9999999999",
        "department": "IT"
        }
        self.fill_form_with_data(initial_rows_count, new_data)
        assert self.verify_row_exist(initial_rows_count, new_data)