const mongoose = require("mongoose");
const {Schema} = mongoose;

const orderSchema = new Schema({
    userId : {
        type : Schema.Types.ObjectId,
        ref : "User",
        required : true
    },
    amount : {
        type : Number,
        required : true,
        min : 0
    }, 
    status : {
        type : String,
        enum : ["pending", "processing", "completed", "cancelled"],
        default : "pending"
    },
    createdAt : {
        type : Date,
        default : Date.now
    },
}, {timestamps : true});

module.exports = mongoose.model("Order", orderSchema);
