const refundService = require("../services/refundService.js");

class RefundController {
    async createRefund(req, res){
        try {
            const {orderId, reason, amount} = req.body;
            if (!orderId || !reason || !amount){
                return res.status(400).json({
                    success : false,
                    message : "Order ID, reason and amount are required"
                });
            }
            const refund = await refundService.createRefund(orderId, reason, amount);
            return res.status(201).json({
                success : true,
                message : "Refund requested successfully",
                refund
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

    async getRefund(req, res){
        try {
            const {id} = req.params;
            if (!id){
                return res.status(400).json({
                    success : false,
                    message : "Refund ID is required"
                });
            }
            const refund = await refundService.getRefund(id);
            return res.status(200).json({
                success : true,
                message : "Money Refunded Successfully",
                refund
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

    async updateRefund(req, res){
        try {
            const {id} = req.params;
            const {status} = req.body;
            if (!id || !status){
                return res.status(400).json({
                    success : false,
                    message : "Refund ID and status are required"
                });
            }
            const refund = await refundService.updateRefund(id, status);
            return res.status(200).json({
                success : true,
                message : "Refund updated successfully",
                refund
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
    async getRefundsByUserId(req, res){
        try {
            const {userId} = req.params;
            if (!userId){
                return res.status(400).json({
                    success : false,
                    message : "User ID is required"
                });
            }
            const refunds = await refundService.getRefundsByUserId(userId);
            return res.status(200).json({
                success : true,
                message : "Refunds fetched successfully",
                refunds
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

module.exports = new RefundController();