const Ticket = require("../model/ticketModel.js");

class TicketService {
    async createTicket(userId, title, description, category){
        try {
            const ticket = await Ticket.create({
                userId,
                title,
                description,
                category
            });
            return ticket;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }

    async updateTicket(id, status, performedBy){
        try {
            const ticket = await Ticket.findByIdAndUpdate(id, {status, performedBy}, {new : true});
            return ticket;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
    async getTickets(){
        try {
            const tickets = await Ticket.find().sort({createdAt: -1});
            return tickets;
        } catch (error) {
            console.log(error.message);
            return {
                success : false,
                message : "Internal server error",
                error : error.message
            };
        }
    }
    async getTicketsByUserId(userId){
        try {
            const tickets = await Ticket.find({ userId }).sort({createdAt: -1});
            return tickets;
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

module.exports = new TicketService();

