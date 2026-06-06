// src/services/pricingService.js
import api from "./api";

/**
 * Maps the frontend form field keys to the API request body field names.
 * The frontend uses camelCase keys; the API uses snake_case.
 */
function mapFormToPayload(formValues) {
  return {
    customer_type: formValues.customerType || formValues.customer_type || "New",
    ram:            formValues.ram || "8GB",
    processor:      formValues.processor || "Intel i5",
    storage:        formValues.storage || "256GB SSD",
    screen_size:    formValues.size || formValues.screen_size || "14 Inch",
    display_type:   formValues.display || formValues.display_type || "LCD",
    graphics:       formValues.graphics || "Integrated",
    battery:        formValues.battery || "4 Cell",
    operating_system: formValues.os || formValues.operating_system || "Windows 11",
    brand:          formValues.brand || "HP",
    warranty:       formValues.warranty || "1 Year",
  };
}

const pricingService = {
  /**
   * POST /api/predict
   * Accepts either the raw frontend form state object or a pre-mapped payload.
   *
   * @param {Object} formValues - Form state from PricingPage
   * @returns {Promise<{
   *   recommended_price: number,
   *   minimum_price: number,
   *   maximum_price: number,
   *   confidence_score: number
   * }>}
   */
  async predictPrice(formValues) {
    const payload = mapFormToPayload(formValues);
    const response = await api.post("/predict", payload);
    return response.data;
  },
};

export default pricingService;
