import pytest
from typing import Dict
from base_test_class import BaseTest

class TestSearchButton(BaseTest):

    ANOTHER_DATA = {
        "firstName": "Ария",
        "lastName": "Минеева", 
        "userEmail": "aria@example.com",
        "age": "29",
        "salary": "50000",
        "department": "International relations"
    }
      
    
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
      
    def verify_rows_contain_substring(self, column_name: str, substring: str) -> bool:
        non_empty_rows = self.count_non_empty_rows()
        column_mapping = {
            'firstName': 0,
            'lastName': 1, 
            'age': 2,
            'userEmail': 3,
            'salary': 4,
            'department': 5
        }
        column_index = column_mapping[column_name]
        rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
        if rows.count() == 0:
            return False
        found_any_row = False
        for i in range(non_empty_rows):
            row = rows.nth(i)
            cells = row.locator(".rt-td")
            cell = cells.nth(column_index)
            actual_value = cell.text_content().strip()
            found_any_row = True
            if substring.lower() not in actual_value.lower():
                return False
        return found_any_row  
    
    def fill_form_with_data(self, initial_rows_count: int, test_data: Dict[str, str]):
        self.edit_buttons.nth(initial_rows_count).click()
        for field, value in test_data.items():
            self.fill_field(field, value)
        self.submit_button.click()    
    
    def test_01_clean_search(self):
        initial_rows_count = self.count_non_empty_rows()
        self.search_input.fill("abc")
        self.search_input.clear()
        final_rows_count = self.count_non_empty_rows()
        assert initial_rows_count == final_rows_count
        
    def test_02_search_by_first_name(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["firstName"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_03_search_by_last_name(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["lastName"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_04_search_by_age(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["age"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_05_search_by_email(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["userEmail"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_06_search_by_salary(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["salary"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_07_search_by_department(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill(self.DEFAULT_DATA["department"])
        assert(self.verify_row_exist(0, self.DEFAULT_DATA))
        
    def test_08_search_by_substring(self):
        while self.count_non_empty_rows() > 0:
            self.delete_buttons.first.click()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        
        self.search_input.fill("ария")
        assert self.verify_rows_contain_substring("firstName", "ария")
        
        self.search_input.fill("example")
        assert self.verify_rows_contain_substring("userEmail", "example")
        
        self.search_input.fill("9")
        assert self.verify_rows_contain_substring("age", "9")
        
        self.search_input.fill("0000")
        assert self.verify_rows_contain_substring("salary", "0000")
        
        self.search_input.fill("t")
        assert self.verify_rows_contain_substring("department", "t")
        
    def test_09_non_existed_substring(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill("management")
        assert self.count_non_empty_rows() == 0
        
    def test_10_case_insensitive_search(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        test_cases = [
        "МАРИЯ",
        "мария",
        "МаРиЯ",
        "maria@example.com",
        "MARIA@EXAMPLE.COM",
        "MaRiA@eXaMpLe.CoM"
        ]
        for search_query in test_cases:
            self.search_input.fill(search_query)
            assert self.count_non_empty_rows() == 1
            
    def test_11_empty_search(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        self.search_input.fill("")
        assert self.count_non_empty_rows() == 2
        
    def test_12_search_after_edit(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        new_data = {
        "firstName": "Анна",
        "lastName": "Иванова", 
        "userEmail": "anna@example.com",
        "age": "25",
        "salary": "750000",
        "department": "QA"
        }
        self.fill_form_with_data(1, new_data)
        self.search_input.fill("Анна")
        assert self.verify_row_exist(0, new_data)
        assert self.count_non_empty_rows() == 1
        
    def test_13_search_after_adding(self):
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.search_input.fill("Мария")
        assert self.verify_row_exist(0, self.DEFAULT_DATA)
        assert self.count_non_empty_rows() == 1
        
    def test_14_search_after_delete(self):
        self.delete_buttons.first.click()
        self.search_input.fill("Kierra")
        data = {
        "firstName": "Kierra",
        "lastName": "Gentry", 
        "age": "29",
        "userEmail": "kierra@example.com",
        "salary": "2000",
        "department": "Legal"
        }
        assert (self.verify_row_exist(0, data) and self.count_non_empty_rows() == 1)
