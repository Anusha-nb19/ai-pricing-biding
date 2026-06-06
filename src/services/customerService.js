// src/services/customerService.js
import api from "./api";

const customerService = {
  /**
   * GET /api/customers
   * @param {Object} params - page, per_page, search, customer_type, sort_by, sort_dir
   */
  async getCustomers(params = {}) {
    const cleanParams = Object.fromEntries(
      Object.entries(params).filter(([, v]) => v !== "" && v != null)
    );
    const response = await api.get("/customers", { params: cleanParams });
    return response.data;
  },

  /**
   * GET /api/customers/:id
   * @param {number} customerId
   */
  async getCustomer(customerId) {
    const response = await api.get(`/customers/${customerId}`);
    return response.data;
  },

  /**
   * POST /api/customers
   * @param {{ customer_name: string, customer_type: string, total_orders?: number, discount_percentage?: number }} data
   */
  async createCustomer(data) {
    const response = await api.post("/customers", data);
    return response.data;
  },

  /**
   * PUT /api/customers/:id
   * @param {number} customerId
   * @param {Object} data - Partial customer fields to update
   */
  async updateCustomer(customerId, data) {
    const response = await api.put(`/customers/${customerId}`, data);
    return response.data;
  },

  /**
   * DELETE /api/customers/:id
   * @param {number} customerId
   */
  async deleteCustomer(customerId) {
    const response = await api.delete(`/customers/${customerId}`);
    return response.data;
  },
};

export default customerService;
