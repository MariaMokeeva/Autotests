import pytest
from playwright.sync_api import  expect
from typing import Dict
from base_test_class import BaseTest

class TestRows(BaseTest):
  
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
  
  def setup_page(self, page_size: int):
      self.clear_all_rows()
      self.page.select_option("select[aria-label='rows per page']", value=str(page_size), timeout=80000)
      
  def add_multiple_rows(self, count: int):
      last_added_data = None
      for i in range(count):
          data_index = i % len(self.TEST_DATA)
          last_added_data = self.TEST_DATA[data_index]
          self.add_new_row_with_data(last_added_data)
      return last_added_data
    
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
        
  def fill_form_with_data(self, initial_rows_count: int, test_data: Dict[str, str]):
        self.edit_buttons.nth(initial_rows_count).click()
        for field, value in test_data.items():
            self.fill_field(field, value)
        self.submit_button.click()  

  @pytest.mark.parametrize("page_size", [
      (5),
      (10),
      (100)
  ])
  
  def test_01_different_rows(self, page_size):
    self.setup_page(page_size)
    rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
    expect(rows).to_have_count(page_size)
    assert self.count_non_empty_rows() == 0
    
  @pytest.mark.parametrize("page_size", [
      (5),
      (10),
      (100)
  ])  
    
  def test_02_stable_data(self, page_size):
    self.setup_page(5)
    self.add_new_row_with_data(self.DEFAULT_DATA)
    self.page.select_option("select[aria-label='rows per page']", value=str(page_size), timeout=80000)
    assert self.verify_row_exist(0, self.DEFAULT_DATA)
    assert self.count_non_empty_rows() == 1
    
  @pytest.mark.parametrize("page_size", [
      (5),
      (10),
      (100)
  ])  
  
  def test_03_same_rows_after_delete(self, page_size):
    self.setup_page(page_size)
    self.add_new_row_with_data(self.DEFAULT_DATA)
    self.delete_buttons.first.click()
    rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
    expect(rows).to_have_count(page_size)

  @pytest.mark.parametrize("page_size", [
      (5),
      (10),
      (100)
  ])  

  def test_04_same_rows_after_edit(self, page_size):
    self.setup_page(page_size)
    self.add_new_row_with_data(self.DEFAULT_DATA)
    self.edit_buttons.first.click()
    edited_data = self.DEFAULT_DATA.copy()
    edited_data["firstName"] = "Name"
    for field, value in edited_data.items():
        self.fill_field(field, value)
    self.submit_button.click()
    rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
    expect(rows).to_have_count(page_size)

  