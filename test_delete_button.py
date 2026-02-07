import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestDeleteButton(BaseTest):
    
    def get_table_data(self) -> list:
        rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
        rows_count = self.count_non_empty_rows()
        table_data = []
        for i in range(rows_count):
            row = rows.nth(i)
            cells = row.locator(".rt-td")
            row_data = {
                "firstName": cells.nth(0).text_content().strip(),
                "lastName": cells.nth(1).text_content().strip(),
                "age": cells.nth(2).text_content().strip(),
                "userEmail": cells.nth(3).text_content().strip(),
                "salary": cells.nth(4).text_content().strip(),
                "department": cells.nth(5).text_content().strip()
            }
            table_data.append(row_data)
        return table_data
      
    def verify_row_removed(self, row_index: int, test_data: Dict[str, str]) -> bool:
        table_rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
        row = table_rows.nth(row_index)
        cells = row.locator(".rt-td")
        if (cells.nth(0).text_content().strip() != test_data["firstName"] and
                cells.nth(1).text_content().strip() != test_data["lastName"] and
                cells.nth(2).text_content().strip() != test_data["age"] and
                cells.nth(3).text_content().strip() != test_data["userEmail"] and
                cells.nth(4).text_content().strip() != test_data["salary"] and
                cells.nth(5).text_content().strip() != test_data["department"]):
            return True
        return False
        
    def test_01_delete_button_visible(self):
        rows_count = self.count_non_empty_rows()
        expect(self.delete_buttons).to_have_count(rows_count)
        for i in range(rows_count):
          expect(self.delete_buttons.nth(i)).to_be_visible()
      
    def test_02_delete_button_clickable(self):
      rows_count = self.count_non_empty_rows()
      if rows_count != 0:
        expect(self.delete_buttons.first).to_be_enabled()
        if rows_count >= 3:
          middle_index = rows_count // 2
          expect(self.delete_buttons.nth(middle_index)).to_be_enabled()
        expect(self.delete_buttons.last).to_be_enabled()
        
    def test_03_delete_last_row(self):
        initial_rows_count = self.count_non_empty_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.delete_buttons.nth(initial_rows_count).click()
        assert self.verify_row_removed(initial_rows_count, self.DEFAULT_DATA)
        
    def test_04_delete_all_rows(self):
        self.clear_all_rows()
        final_rows_count = self.count_non_empty_rows()
        assert final_rows_count == 0
            
    def test_05_delete_from_empty_table(self):
        self.clear_all_rows()
        expect(self.delete_buttons).to_have_count(0)
        
    def test_06_delete_after_search(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        search_name = self.DEFAULT_DATA["firstName"]
        self.search_input.fill(search_name)
        self.delete_buttons.first.click()
        self.search_input.clear()
        assert self.verify_row_removed(0, self.DEFAULT_DATA)
        
    def test_07_delete_after_edit(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.edit_buttons.first.click()
        edited_data = {"firstName": "Name", "lastName": "LastName", "userEmail": "1@test.com", "age": "19", "salary": "10000", "department": "1"}
        for field, value in edited_data.items():
            self.fill_field(field, value)
        self.submit_button.click()
        self.delete_buttons.first.click()
        assert self.count_non_empty_rows() == 0
        
    def test_08_delete_first_row(self):
        initial_count = self.count_non_empty_rows()
        data = self.get_table_data()
        second_row_data = data[1]
        self.delete_buttons.first.click()
        assert self.count_non_empty_rows() == initial_count - 1
        assert self.get_table_data()[0] == second_row_data
        
    def test_09_delete_middle_row(self):
        initial_count = self.count_non_empty_rows()
        middle_index = 1
        self.delete_buttons.nth(middle_index).click()
        data = {
              "firstName": "Alden",
              "lastName": "Cantrell", 
              "userEmail": "alden@example.com",
              "age": "45",
              "salary": "12000",
              "department": "Compliance"
        }
        assert self.count_non_empty_rows() == initial_count - 1
        assert self.verify_row_removed(1, data)