const orderService = require("../services/orderService.js")

class OrderController {
    async getOrder(req, res){
        try {
            const {id} = req.params;
            console.log("Receiving Request for Order ID:", `"${id}"`); // Added to debug Postman
            if (!id) {
                return res.status(400).json({
                    success : false,
                    message : "Order ID is required"
                });
            }
            const order = await orderService.getOrder(id);

            if (!order){
                return res.status(404).json({
                    success : false,
                    message : "Order not found"
                });
            }

            return res.status(200).json({
                success : true,
                message : "Order fetched successfully",
                order
            });
        } catch (error) {
            console.log(error.message);
            return res.json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
    async getOrdersByUserId(req, res){
        try {
            const {userId} = req.params;
            if (!userId) {
                return res.status(400).json({
                    success : false,
                    message : "User ID is required"
                });
            }
            const orders = await orderService.getOrdersByUserId(userId);
            return res.status(200).json({
                success : true,
                message : "Orders fetched successfully",
                orders
            });
        } catch (error) {
            console.log(error.message);
            return res.json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
}

module.exports = new OrderController();