const Order = require("../model/orderModel.js");

class OrderService {
    async getOrder(id){
        try {
            const order = await Order.findById(id);
            console.log("DB lookup result:", order);
            return order;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async getOrdersByUserId(userId){
        try {
            const orders = await Order.find({ userId });
            return orders;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async updateOrder(id, data){
        try {
            console.log("Updating order with ID:", `"${id}"`);
            console.log("Update data:", data);
            const order = await Order.findByIdAndUpdate(id, data, {new : true});
            console.log("Updated order:", order);
            return order;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
}

module.exports = new OrderService();