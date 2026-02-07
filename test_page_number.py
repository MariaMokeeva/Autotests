import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestPageNumber(BaseTest):
  
    TEST_DATA = [
            {"firstName": "User1", "lastName": "User1", "userEmail": "user1@test.com", "age": "20", "salary": "100000", "department": "IT"},
            {"firstName": "User2", "lastName": "User2", "userEmail": "user2@test.com", "age": "21", "salary": "200000", "department": "IT"},
            {"firstName": "User3", "lastName": "User3", "userEmail": "user3@test.com", "age": "22", "salary": "300000", "department": "IT"},
            {"firstName": "User4", "lastName": "User4", "userEmail": "user4@test.com", "age": "23", "salary": "400000", "department": "IT"},
            {"firstName": "User5", "lastName": "User5", "userEmail": "user5@test.com", "age": "24", "salary": "500000", "department": "IT"},
            {"firstName": "User6", "lastName": "User6", "userEmail": "user6@test.com", "age": "25", "salary": "600000", "department": "IT"},
            {"firstName": "User7", "lastName": "User7", "userEmail": "user7@test.com", "age": "26", "salary": "700000", "department": "IT"},
            {"firstName": "User8", "lastName": "User8", "userEmail": "user8@test.com", "age": "27", "salary": "800000", "department": "IT"},
            {"firstName": "User9", "lastName": "User9", "userEmail": "user9@test.com", "age": "28", "salary": "900000", "department": "IT"},
            {"firstName": "User10", "lastName": "User10", "userEmail": "user10@test.com", "age": "29", "salary": "1000000", "department": "IT"},
            {"firstName": "User11", "lastName": "User11", "userEmail": "user11@test.com", "age": "30", "salary": "1100000", "department": "IT"},
        ]
  
    @property
    def page_number_input(self):
        return self.page.locator("input[aria-label='jump to page']")
      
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
      
    def add_multiple_rows(self, count: int):
      last_added_data = None
      for i in range(count):
          data_index = i % len(self.TEST_DATA)
          last_added_data = self.TEST_DATA[data_index]
          self.add_new_row_with_data(last_added_data)
      return last_added_data
    
    def setup_page(self, page_size: int):
      self.page.select_option("select[aria-label='rows per page']", value=str(page_size), timeout=80000)
      self.clear_all_rows()
      
    def set_page_number(self, page_number: str):
        self.page_number_input.clear()
        self.page_number_input.fill(page_number)
        self.page.keyboard.press("Enter")
        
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
      
    def test_01_page_window_visible(self):
      self.page.wait_for_timeout(1000)
      expect(self.page_number_input).to_be_visible()
      expect(self.page_number_input).to_have_value("1")
      
    @pytest.mark.parametrize("page_size, rows_to_add", [
      (5, 6),
      (10, 11),
      (100, 101)
    ])
      
    def test_02_new_page_after_add(self, page_size, rows_to_add):
        self.setup_page(page_size)
        last_added_data = self.add_multiple_rows(rows_to_add)
        self.set_page_number("2")
        expect(self.page_number_input).to_have_value("2")
        assert (self.verify_row_exist(0, last_added_data) and self.count_non_empty_rows() == 1)
        self.set_page_number("1")
        expect(self.page_number_input).to_have_value("1")
        new_data = self.get_table_data()
        expected_rows = rows_to_add - 1
        for i in range(expected_rows):
            expected_data_index = i % len(self.TEST_DATA)
            assert self.TEST_DATA[expected_data_index] == new_data[i]
          
        
    def test_03_input_invalid_number(self):
        self.set_page_number("2")
        expect(self.page_number_input).to_have_value("1")
        
    def test_04_empty_table(self):
      self.clear_all_rows()
      expect(self.page_number_input).to_have_value("1")
        
    @pytest.mark.parametrize("page_size, rows_to_add", [
      (5, 5),
      (10, 10),
      (100, 100)
    ])
    
    def test_04_max_rows_fulled(self, page_size, rows_to_add):
      self.setup_page(page_size)
      self.add_multiple_rows(rows_to_add)
      self.set_page_number("2")
      expect(self.page_number_input).to_have_value("1")
      
    @pytest.mark.parametrize("page_size, rows_to_add", [
      (5, 6),
      (10, 11),
      (100, 101)
    ])
      
    def test_05_new_page_after_delete(self, page_size, rows_to_add):
      self.setup_page(page_size)
      self.add_multiple_rows(rows_to_add)
      self.set_page_number("2")
      self.delete_buttons.first.wait_for(state="visible")
      self.delete_buttons.first.click()
      expect(self.page_number_input).to_have_value("2")
      new_data = self.get_table_data()
      expected_rows = min(page_size, rows_to_add - 1)
      for i in range(expected_rows):
          expected_data_index = i % len(self.TEST_DATA)
          assert self.TEST_DATA[expected_data_index] == new_data[i]
          
    @pytest.mark.parametrize("page_size, rows_to_add", [
      (5, 6),
      (10, 11),
      (100, 101)
    ])
    
    def test_05_new_page_after_search(self, page_size, rows_to_add):
        self.setup_page(page_size)
        last_added_data = self.add_multiple_rows(rows_to_add)
        self.search_input.fill("IT")
        self.set_page_number("2")
        expect(self.page_number_input).to_have_value("2")
        assert (self.verify_row_exist(0, last_added_data) and self.count_non_empty_rows() == 1)
        self.set_page_number("1")
        expect(self.page_number_input).to_have_value("1")
        new_data = self.get_table_data()
        expected_rows = rows_to_add - 1
        for i in range(expected_rows):
            expected_data_index = i % len(self.TEST_DATA)
            assert self.TEST_DATA[expected_data_index] == new_data[i]