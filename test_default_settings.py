import pytest
from playwright.sync_api import expect
from typing import Dict
from base_test_class import BaseTest

class TestDefaultSettings(BaseTest):
  test_data_1 = {"firstName": "Cierra", "lastName": "Vega", "userEmail": "cierra@example.com", "age": "39", "salary": "10000", "department": "Insurance"}
  test_data_2 = {"firstName": "Alden", "lastName": "Cantrell", "userEmail": "alden@example.com", "age": "45", "salary": "12000", "department": "Compliance"}
  test_data_3 = {"firstName": "Kierra", "lastName": "Gentry", "userEmail": "kierra@example.com", "age": "29", "salary": "2000", "department": "Legal"}
  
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
      
  def fill_form_with_data(self, initial_rows_count: int, test_data: Dict[str, str]):
        self.edit_buttons.nth(initial_rows_count).click()
        for field, value in test_data.items():
            self.fill_field(field, value)
        self.submit_button.click()    
  
  def test_01_reload_page(self):
    data = self.get_table_data()
    self.page.reload()
    new_data = self.get_table_data()
    assert data == new_data
    
  def test_02_delete_and_reload(self):
    data = self.get_table_data()
    self.clear_all_rows()
    self.page.reload()
    new_data = self.get_table_data()
    assert data == new_data
    
  def test_03_edit_and_reload(self):
    data = self.get_table_data()
    new_data = {
        "firstName": "Анна",
        "lastName": "Иванова", 
        "userEmail": "anna@example.com",
        "age": "25",
        "salary": "750000",
        "department": "QA"
        }
    self.fill_form_with_data(0, new_data)
    self.page.reload()
    new_data = self.get_table_data()
    assert data == new_data
    
  def test_04_add_and_reload(self):
    data = self.get_table_data()
    self.add_new_row_with_data(self.DEFAULT_DATA)
    self.page.reload()
    new_data = self.get_table_data()
    assert data == new_data
    
  def test_05_change_number_of_rows_and_reload(self):
    data = self.get_table_data()
    self.page.select_option("select[aria-label='rows per page']", value=str(5), timeout=80000)
    self.page.reload()
    rows = self.page.locator(".rt-tbody .rt-tr:not(.rt-tr-group)")
    expect(rows).to_have_count(10)
    new_data = self.get_table_data()
    assert data == new_data
    
  def test_06_elements_section_buttons(self):
    elements_buttons = [
        "Text Box",
        "Check Box", 
        "Radio Button",
        "Web Tables",
        "Buttons",
        "Links",
        "Broken Links - Images",
        "Upload and Download",
        "Dynamic Properties",
    ]

    for button_text in elements_buttons:
        button = self.page.locator(f"//li[contains(@class, 'btn')]//span[text()='{button_text}']")
        expect(button).to_be_visible()
        expect(button).to_be_enabled()