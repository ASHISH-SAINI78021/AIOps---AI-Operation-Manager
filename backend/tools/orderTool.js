const orderService = require("../services/orderService.js");

class OrderTool {
    async getOrder(id){
        try {
            const order = await orderService.getOrder(id);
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

    async updateOrder(id, data){
        try {
            const order = await orderService.updateOrder(id, data);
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

module.exports = new OrderTool();