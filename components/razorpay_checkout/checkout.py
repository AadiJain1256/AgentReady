import streamlit as st


RAZORPAY_CHECKOUT_JS = """
export default function(component) {
    const {
        data,
        parentElement,
        setTriggerValue
    } = component;

    let button = parentElement.querySelector("#razorpay-pay-button");

    if (!button) {
        button = document.createElement("button");
        button.id = "razorpay-pay-button";
        button.innerText = "Pay with Razorpay TEST";
        parentElement.appendChild(button);
    }

    function openCheckout() {

        if (!window.Razorpay) {
            const script = document.createElement("script");

            script.src = "https://checkout.razorpay.com/v1/checkout.js";

            script.onload = () => {
                createCheckout();
            };

            document.head.appendChild(script);

        } else {
            createCheckout();
        }
    }

    function createCheckout() {

        const options = {
            key: data.key,
            amount: data.amount,
            currency: "INR",
            name: "AgentReady",
            description: "AgentReady Test Payment",
            order_id: data.order_id,

            handler: function(response) {

                setTriggerValue(
                    "payment",
                    {
                        razorpay_payment_id:
                            response.razorpay_payment_id,

                        razorpay_order_id:
                            response.razorpay_order_id,

                        razorpay_signature:
                            response.razorpay_signature
                    }
                );
            }
        };

        const razorpay = new window.Razorpay(options);

        razorpay.on(
            "payment.failed",
            function(response) {

                setTriggerValue(
                    "failure",
                    {
                        code: response.error.code,
                        description:
                            response.error.description
                    }
                );
            }
        );

        razorpay.open();
    }

    button.onclick = openCheckout;

    return () => {
        button.onclick = null;
    };
}
"""


razorpay_checkout = st.components.v2.component(
    name="agentready_razorpay_checkout",
    js=RAZORPAY_CHECKOUT_JS,
)