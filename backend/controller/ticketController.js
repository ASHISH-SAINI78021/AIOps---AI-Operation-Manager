const ticketService = require("../services/ticketService.js");
const auditService = require("../services/auditService.js");

class TicketController {
    async createTicket(req, res){
        try {
            const {userId, title, description, category} = req.body;
            console.log("Route has been called");
            if (!userId || !title || !description || !category){
                return res.status(400).json({
                    success : false,    
                    message : "User ID, title, description and category are required"
                });
            }
            const ticket = await ticketService.createTicket(userId, title, description, category);
            // await auditService.createAuditLog(userId, "Ticket created", ticket);
            console.log("Ticket Created", ticket);
            return res.status(201).json({
                success : true,
                message : "Ticket created successfully",
                ticket
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }

    async updateTicket(req, res){
        try {
            const {id, status, performedBy} = req.body;
            if (!id || !status || !performedBy){
                return res.status(400).json({
                    success : false,
                    message : "ID and status and performedBy are required"
                });
            }
            const ticket = await ticketService.updateTicket(id, status);
            await auditService.createAuditLog(performedBy, `Status changed to ${status}`, ticket);
            return res.status(200).json({
                success : true,
                message : "Ticket updated successfully",
                ticket
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
    async getTickets(req, res){
        try {
            const tickets = await ticketService.getTickets();
            // Handle error response from service
            if (tickets && tickets.success === false) {
                return res.status(500).json(tickets);
            }
            return res.status(200).json({
                success : true,
                message : "Tickets fetched successfully",
                tickets
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
    async getTicketsByUserId(req, res){
        try {
            const {userId} = req.params;
            if (!userId){
                return res.status(400).json({
                    success : false,
                    message : "User ID is required"
                });
            }
            const tickets = await ticketService.getTicketsByUserId(userId);
            return res.status(200).json({
                success : true,
                message : "Tickets fetched successfully",
                tickets
            });
        } catch (error) {
            console.log(error.message);
            return res.status(500).json({
                success : false,
                message : "Internal server error",
                error : error.message
            });
        }
    }
}

module.exports = new TicketController();