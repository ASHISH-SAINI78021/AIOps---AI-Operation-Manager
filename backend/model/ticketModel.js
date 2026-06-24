const mongoose = require("mongoose");
const {Schema} = mongoose;

const ticketSchema = new Schema({
    userId : {
        type : Schema.Types.ObjectId,
        ref : "User",
        required : true
    },
    title : {
        type : String,
        required : true
    },
    description : {
        type : String,
        required : true
    },
    status : {
        type : String,
        enum : ["open", "in_progress", "resolved", "closed"],
        default : "open"
    },
    category :{
        type : String,
        enum : [
            "payment",
            "refund",
            "technical",
            "delivery",
            "other"
        ],
        default : "other"
    }
}, {timestamps : true});

module.exports = mongoose.model("Ticket", ticketSchema);