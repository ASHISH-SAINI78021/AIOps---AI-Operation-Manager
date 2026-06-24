const ticketService = require("../services/ticketService.js");

class TicketTool {
    async createTicket(userId, title, description, category) {
        try {
            const ticket = await ticketService.createTicket(userId, title, description, category);
            return ticket;
        } catch (error) {
            console.log(error.message);
            return {
                success: false,
                message: "Internal server error",
                error: error.message
            };
        }
    }

    async updateTicket(id, status, performedBy) {
        try {
            const ticket = await ticketService.updateTicket(id, status, performedBy);
            return ticket;
        } catch (error) {
            console.log(error.message);
            return {
                success: false,
                message: "Internal server error",
                error: error.message
            };
        }
    }
}

module.exports = new TicketTool();
