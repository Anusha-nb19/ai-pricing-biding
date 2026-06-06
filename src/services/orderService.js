// src/services/orderService.js
import api from "./api";

const orderService = {
  /**
   * GET /api/orders
   * Fetch paginated, searchable, filterable orders.
   *
   * @param {Object} params
   * @param {number}  [params.page=1]
   * @param {number}  [params.per_page=10]
   * @param {string}  [params.search]
   * @param {string}  [params.brand]           - exact brand filter
   * @param {string}  [params.customer_type]   - "New" | "Regular"
   * @param {number}  [params.min_price]
   * @param {number}  [params.max_price]
   * @param {string}  [params.sort_by]         - column name
   * @param {string}  [params.sort_dir]        - "asc" | "desc"
   * @returns {Promise<{ data: Order[], pagination: Pagination }>}
   */
  async getOrders(params = {}) {
    // Strip empty/undefined values so the URL stays clean
    const cleanParams = Object.fromEntries(
      Object.entries(params).filter(([, v]) => v !== "" && v != null)
    );
    const response = await api.get("/orders", { params: cleanParams });
    return response.data;
  },

  /**
   * GET /api/orders/:id
   * @param {number} orderId
   */
  async getOrder(orderId) {
    const response = await api.get(`/orders/${orderId}`);
    return response.data;
  },

  /**
   * POST /api/orders
   * @param {Object} orderData
   */
  async createOrder(orderData) {
    const response = await api.post("/orders", orderData);
    return response.data;
  },

  /**
   * DELETE /api/orders/:id
   * @param {number} orderId
   */
  async deleteOrder(orderId) {
    const response = await api.delete(`/orders/${orderId}`);
    return response.data;
  },

  /**
   * GET /api/orders/stats
   * Returns summary statistics (total orders, avg price, by-brand breakdown).
   */
  async getStats() {
    const response = await api.get("/orders/stats");
    return response.data;
  },
};

export default orderService;
