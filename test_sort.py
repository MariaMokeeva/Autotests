import pytest
from playwright.sync_api import  expect
from typing import Dict
from base_test_class import BaseTest

from collections import Counter

class TestSort(BaseTest):
    
    ANOTHER_DATA = {
        "firstName": "Ария",
        "lastName": "Минеева", 
        "userEmail": "aria@example.com",
        "age": "19",
        "salary": "50000",
        "department": "International relations"
    }
    
    def get_header(self, index):
        return self.page.locator(".rt-th").nth(index)
        
    def fill_form_with_data(self, initial_rows_count: int, test_data: Dict[str, str]):
        self.edit_buttons.nth(initial_rows_count).click()
        for field, value in test_data.items():
            self.fill_field(field, value)
        self.submit_button.click()    
        
    def verify_sorting(self, column_index: int, is_descending: bool = False, is_numeric: bool = False) -> bool:
        cells = self.page.locator(f".rt-tbody .rt-tr .rt-td:nth-child({column_index + 1})")
        values = []
        for i in range(self.count_non_empty_rows()):
            value_text = cells.nth(i).text_content().strip()
            if is_numeric:
                value = int(value_text)
            else:
                value = value_text
            values.append(value)
        expected = sorted(values, reverse=is_descending)
        if (values == expected):
            return True
        return False
        
    def verify_rows_integrity_after_sort(self, original_data: list) -> bool:
        current_data = self.get_table_data()
        def row_to_tuple(row):
            return (row["firstName"], row["lastName"], row["age"], 
                    row["userEmail"], row["salary"], row["department"])
        original = [row_to_tuple(row) for row in original_data]
        current = [row_to_tuple(row) for row in current_data]
        return Counter(original) == Counter(current)
        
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
    
    def test_01_first_name_visible_and_clickable(self):
        header = self.get_header(0)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
      
    def test_02_last_name_visible_and_clickable(self):
        header = self.get_header(1)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
      
    def test_03_age_visible_and_clickable(self):
        header = self.get_header(2)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
      
    def test_04_email_visible_and_clickable(self):
        header = self.get_header(3)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
      
    def test_05_salary_visible_and_clickable(self):
        header = self.get_header(4)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
      
    def test_06_department_visible_and_clickable(self):
        header = self.get_header(5)
        expect(header).to_be_visible()
        expect(header).to_be_enabled()
        
    def test_07_sort_ascending_by_first_name(self):
        original_data = self.get_table_data()
        header = self.get_header(0)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_08_sort_ascending_by_last_name(self):
        original_data = self.get_table_data()
        header = self.get_header(1)
        header.click()
        assert self.verify_sorting(column_index=1, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_09_sort_ascending_by_age(self):
        original_data = self.get_table_data()
        header = self.get_header(2)
        header.click()
        assert self.verify_sorting(column_index=2, is_descending=False, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_10_sort_ascending_by_email(self):
        original_data = self.get_table_data()
        header = self.get_header(3)
        header.click()
        assert self.verify_sorting(column_index=3, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_11_sort_ascending_by_salary(self):
        original_data = self.get_table_data()
        header = self.get_header(4)
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=False, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_12_sort_ascending_by_department(self):
        original_data = self.get_table_data()
        header = self.get_header(5)
        header.click()
        assert self.verify_sorting(column_index=5, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_13_sort_descending_by_first_name(self):
        original_data = self.get_table_data()
        header = self.get_header(0)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_14_sort_descending_by_last_name(self):
        original_data = self.get_table_data()
        header = self.get_header(1)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=1, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_15_sort_descending_by_age(self):
        original_data = self.get_table_data()
        header = self.get_header(2)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=2, is_descending=True, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_16_sort_descending_by_email(self):
        original_data = self.get_table_data()
        header = self.get_header(3)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=3, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_17_sort_descending_by_salary(self):
        original_data = self.get_table_data()
        header = self.get_header(4)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=True, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_18_sort_descending_by_department(self):
        original_data = self.get_table_data()
        header = self.get_header(5)
        header.click()
        header.click()
        assert self.verify_sorting(column_index=5, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    #при нажатии 2 раза на action ничего не меняется, при повторном нажатии происходит reverse
    def test_19_sort_ascending_by_action(self):
        data_before = self.get_table_data()
        header = self.get_header(6)
        header.click()
        data_after = self.get_table_data()
        assert data_before == data_after
            
    def test_20_sort_descending_by_action(self):
        data_before = self.get_table_data()
        header = self.get_header(6)
        header.click()
        header.click()
        data_after = self.get_table_data()
        assert data_before == list(reversed(data_after))
        
    def test_21_check_not_stable_sort(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        data_before = self.get_table_data()
        header = self.get_header(2)
        header.click()
        data_after = self.get_table_data()
        assert data_before == data_after
        
        header.click()
        data_after = self.get_table_data()
        assert data_before == list(reversed(data_after))
        
    def test_22_sort_after_delete(self):
        self.delete_buttons.first.click()
        original_data = self.get_table_data()
        header = self.get_header(0)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_23_sort_after_edit_str(self):
        new_data = {
        "firstName": "Y",
        "lastName": "Y", 
        "userEmail": "anna@example.com",
        "age": "25",
        "salary": "750000",
        "department": "QA"
        }
        self.fill_form_with_data(1, new_data)
        original_data = self.get_table_data()
        header = self.get_header(0)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_24_sort_after_edit_int(self):
        new_data = {
        "firstName": "Y",
        "lastName": "Y", 
        "userEmail": "anna@example.com",
        "age": "25",
        "salary": "750000",
        "department": "QA"
        }
        self.fill_form_with_data(1, new_data)
        original_data = self.get_table_data()
        header = self.get_header(4)
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=False, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=True, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_25_sort_after_search_str(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        self.search_input.fill("19")
        original_data = self.get_table_data()
        header = self.get_header(0)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=False, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        header.click()
        assert self.verify_sorting(column_index=0, is_descending=True, is_numeric=False)
        assert self.verify_rows_integrity_after_sort(original_data)
        
    def test_26_sort_after_search_int(self):
        self.clear_all_rows()
        self.add_new_row_with_data(self.DEFAULT_DATA)
        self.add_new_row_with_data(self.ANOTHER_DATA)
        self.search_input.fill("19")
        original_data = self.get_table_data()
        header = self.get_header(4)
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=False, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)
        header.click()
        assert self.verify_sorting(column_index=4, is_descending=True, is_numeric=True)
        assert self.verify_rows_integrity_after_sort(original_data)