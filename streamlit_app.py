import os
import streamlit as st

from app.agent.shopping_agent import shop
from app.commerce.cart import Cart
from app.commerce.order import Order
from app.payment.razorpay_client import RazorpayClient
from app.payment.sample_payment import process_sample_payment
from components.razorpay_checkout import checkout


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AgentReady",
    page_icon="🛒",
    layout="wide",
)


# =========================================================
# SESSION STATE
# =========================================================

if "cart" not in st.session_state:
    st.session_state["cart"] = Cart()


# =========================================================
# MODE SELECTION
# =========================================================

st.title("AgentReady 🛒")
st.caption("AI-commerce agent testing and shopping system")

st.subheader("What would you like to do?")

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "🛍️ Customer",
        use_container_width=True,
    ):
        st.session_state["mode"] = "Customer"

with col2:
    if st.button(
        "🏪 Merchant",
        use_container_width=True,
    ):
        st.session_state["mode"] = "Merchant"

mode = st.session_state.get(
    "mode",
    None,
)


# =========================================================
# CUSTOMER MODE
# =========================================================

if mode == "Customer":

    # -----------------------------------------------------
    # Customer Header
    # -----------------------------------------------------

    col1, col2 = st.columns([6, 1])

    with col1:
        st.header("Customer")

    with col2:
        st.button(
            "🛒 Cart",
            use_container_width=True,
        )


    # -----------------------------------------------------
    # Product Search
    # -----------------------------------------------------

    search_clicked = False

    with st.container(border=True):

        st.subheader("🔎 Product Search")

        search_col, button_col = st.columns([5, 1])

        with search_col:

            request = st.text_input(
                "What are you looking for?",
                placeholder=(
                    "Example: I want shoes under ₹2000 "
                    "with rating above 4"
                ),
            )

        with button_col:

            search_clicked = st.button(
                "Search",
                use_container_width=True,
            )


    if search_clicked:

        if not request.strip():

            st.warning(
                "Please enter a shopping request."
            )

        else:

            result = shop(request)

            st.session_state[
                "customer_result"
            ] = result


    # -----------------------------------------------------
    # Product Results
    # -----------------------------------------------------

    if "customer_result" in st.session_state:

        result = st.session_state[
            "customer_result"
        ]

        ranked_products = result[
            "ranked_products"
        ]

        st.subheader(
            "Shopping Results"
        )

        if not ranked_products:

            st.warning(
                "No products satisfy your requirements."
            )

        else:

            for index, item in enumerate(
                ranked_products
            ):

                product = item[
                    "product"
                ]

                with st.container(
                    border=True
                ):

                    col1, col2 = st.columns(
                        [5, 1]
                    )

                    with col1:

                        st.subheader(
                            product.get(
                                "name",
                                "Unnamed Product",
                            )
                        )

                        st.write(
                            f"**Price:** "
                            f"₹{product.get('selling_price', 'N/A')}"
                        )

                        st.write(
                            f"**Rating:** "
                            f"{product.get('rating', 'N/A')}"
                        )

                    with col2:

                        if st.button(
                            "🛒 Add to Cart",
                            key=f"add_to_cart_{index}",
                            use_container_width=True,
                        ):

                            st.session_state[
                                "cart"
                            ].add_product(
                                product
                            )

                            st.success(
                                f"{product.get('name', 'Product')} "
                                "added to cart."
                            )


    # -----------------------------------------------------
    # Cart
    # -----------------------------------------------------

    with st.container(border=True):

        st.subheader(
            "🛒 Your Cart"
        )

        cart = st.session_state[
            "cart"
        ]

        if not cart.items:

            st.info(
                "Your cart is empty."
            )

        else:

            for index, item in enumerate(
                cart.items
            ):

                product = item.product

                col1, col2, col3, col4 = st.columns(
                    [3, 1, 1, 1]
                )

                with col1:

                    st.write(
                        product.get(
                            "name",
                            "Unnamed Product",
                        )
                    )

                with col2:

                    st.write(
                        f"Qty: {item.quantity}"
                    )

                with col3:

                    st.write(
                        f"₹{item.subtotal:.2f}"
                    )

                with col4:

                    if st.button(
                        "Remove",
                        key=f"remove_cart_{index}",
                    ):

                        cart.remove_product(
                            product["source_uniq_id"]
                        )

                        st.rerun()

            st.write(
                f"**Cart Total: ₹{cart.total:.2f}**"
            )


    # -----------------------------------------------------
    # Order Creation
    # -----------------------------------------------------

    st.subheader(
        "Checkout"
    )

    if st.button(
        "Create Order"
    ):

        if not cart.items:

            st.warning(
                "Your cart is empty."
            )

        else:

            order = Order.from_cart(
                cart
            )

            st.session_state[
                "order"
            ] = order

            st.success(
                f"Order created successfully: "
                f"{order.order_id}"
            )


    # =====================================================
    # PAYMENT
    # =====================================================

    if "order" in st.session_state:

        order = st.session_state[
            "order"
        ]

        if order.payment_status == "PAID":

            st.success(
                "Payment completed successfully."
            )

            st.write(
                f"**Order Status:** "
                f"{order.status}"
            )

        else:

            st.subheader(
                "Payment"
            )

            payment_method = st.radio(
                "Select Payment Method",
                [
                    "Sample Payment",
                    "Razorpay TEST",
                ],
            )


            # -------------------------------------------------
            # SAMPLE PAYMENT
            # -------------------------------------------------

            if payment_method == "Sample Payment":

                st.caption(
                    "Demo payment only — "
                    "no real money or banking details required."
                )

                demo_pin = st.text_input(
                    "Enter Demo PIN",
                    type="password",
                )

                if st.button(
                    "Pay with Sample Payment"
                ):

                    result = process_sample_payment(
                        order,
                        demo_pin,
                    )

                    if result["success"]:

                        st.session_state[
                            "order"
                        ] = order

                        st.success(
                            f"{result['message']} "
                            f"Payment ID: "
                            f"{result['payment_id']}"
                        )

                        st.rerun()

                    else:

                        st.error(
                            result["message"]
                        )


            # -------------------------------------------------
            # RAZORPAY TEST
            # -------------------------------------------------

            else:

                razorpay_key_id = os.getenv(
                    "RAZORPAY_KEY_ID"
                )

                if not razorpay_key_id:

                    st.error(
                        "Razorpay Key ID is missing."
                    )

                else:

                    if order.razorpay_order_id is None:

                        if st.button(
                            "Create Razorpay TEST Order"
                        ):

                            razorpay = RazorpayClient()

                            razorpay_order = (
                                razorpay.create_order(
                                    amount=order.total,
                                    receipt=order.order_id,
                                )
                            )

                            order.razorpay_order_id = (
                                razorpay_order["id"]
                            )

                            st.session_state[
                                "order"
                            ] = order

                            st.success(
                                "Razorpay TEST order created: "
                                f"{order.razorpay_order_id}"
                            )

                            st.rerun()

                    else:

                        st.success(
                            "Razorpay TEST order: "
                            f"{order.razorpay_order_id}"
                        )

                        st.subheader(
                            "Razorpay TEST Checkout"
                        )

                        checkout(
                            key_id=razorpay_key_id,
                            amount=int(
                                round(
                                    order.total * 100
                                )
                            ),
                            order_id=(
                                order.razorpay_order_id
                            ),
                            key="agentready_payment",
                        )


# =========================================================
# MERCHANT MODE
# =========================================================

elif mode == "Merchant":

    st.header("🏪 Merchant")

    st.caption(
        "Test whether your catalog is ready "
        "for agent-driven commerce."
    )


    # =====================================================
    # TEST YOUR OWN AGENT REQUEST
    # =====================================================

    with st.container(border=True):

        st.subheader(
            "🧪 Test Your Own Agent Request"
        )

        st.caption(
            "Enter a shopping request and AgentReady "
            "will analyze that exact request through "
            "the merchant validation pipeline."
        )

        agent_request = st.text_input(
            "Agent Request",
            placeholder=(
                "Example: I want a shirt under ₹1500 "
                "with rating above 4"
            ),
            key="manual_agent_request",
        )

        if st.button(
            "Test Agent Request",
            key="test_agent_request",
            use_container_width=True,
        ):

            if not agent_request.strip():

                st.warning(
                    "Please enter an agent request."
                )

            else:

                from app.merchant.journey_simulator import (
                    JourneySimulator,
                    repair_and_retest,
                )

                from app.merchant.audit import (
                    build_audit_record,
                )

                simulator = JourneySimulator()

                journey = simulator.run(
                    agent_request,
                    limit=10,
                )

                repair_result = repair_and_retest(
                    journey
                )

                audit = build_audit_record(
                    journey.request,
                    journey,
                    repair_result,
                )

                st.session_state[
                    "manual_agent_audit"
                ] = audit


    # =====================================================
    # MANUAL REQUEST RESULT
    # =====================================================

    if "manual_agent_audit" in st.session_state:

        audit = st.session_state[
            "manual_agent_audit"
        ]

        with st.container(border=True):

            st.subheader(
                "📋 Agent Request Analysis"
            )

            st.caption(
                "Request tested"
            )

            st.code(
                audit["request"],
                language=None,
            )

            # -------------------------------------------------
            # Final Result
            # -------------------------------------------------

            st.write("### Final Result")

            if audit["final_status"] == "PASS":

                st.success(
                    "✓ Request successfully handled."
                )

            else:

                st.error(
                    "✗ Request could not be successfully handled."
                )


            # -------------------------------------------------
            # Journey Analysis
            # -------------------------------------------------

            st.write(
                "### Journey Analysis"
            )

            for step in audit["test"]["steps"]:

                if step["status"] == "PASS":

                    st.success(
                        f"✓ **{step['stage']}** — "
                        f"{step['details']}"
                    )

                else:

                    st.error(
                        f"✗ **{step['stage']}** — "
                        f"{step['details']}"
                    )


            # -------------------------------------------------
            # Diagnosis
            # -------------------------------------------------

            diagnosis = audit.get(
                "diagnosis"
            )

            if diagnosis:

                st.write(
                    "### Diagnosis"
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        f"**Failure Stage**  \n"
                        f"{diagnosis['stage']}"
                    )

                with col2:

                    st.write(
                        f"**Failure Type**  \n"
                        f"{diagnosis['failure_type']}"
                    )

                st.info(
                    f"**Why it failed:** "
                    f"{diagnosis['root_cause']}"
                )

                st.write(
                    f"**What is needed:** "
                    f"{diagnosis['recommended_action']}"
                )

                st.write(
                    f"**Automatically Fixable:** "
                    f"{'Yes' if diagnosis['fixable'] else 'No'}"
                )

            else:

                st.success(
                    "No defect detected. "
                    "The request passed all checks."
                )


            # -------------------------------------------------
            # Automatic Fix
            # -------------------------------------------------

            fix = audit.get(
                "fix"
            )

            if fix and fix.get(
                "applied"
            ):

                st.write(
                    "### Automatic Fix"
                )

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.write(
                        f"**Field**  \n"
                        f"`{fix['field']}`"
                    )

                with col2:

                    st.write(
                        f"**Before**  \n"
                        f"`{fix['old_value']}`"
                    )

                with col3:

                    st.write(
                        f"**After**  \n"
                        f"`{fix['new_value']}`"
                    )

                st.success(
                    f"Fix applied: "
                    f"{fix['reason']}"
                )


            # -------------------------------------------------
            # Retest
            # -------------------------------------------------

            retest = audit.get(
                "retest"
            )

            if retest:

                st.write(
                    "### Retest"
                )

                if retest["final_status"] == "PASS":

                    st.success(
                        "✓ Retest passed — "
                        "the issue was successfully resolved."
                    )

                else:

                    st.error(
                        "✗ Retest failed — "
                        "the issue could not be resolved."
                    )


    # =====================================================
    # MERCHANT READINESS TEST
    # =====================================================

    with st.container(border=True):

        st.subheader(
            "🧪 Merchant Readiness"
        )

        st.caption(
            "Run controlled scenarios to evaluate "
            "whether your catalog is ready for "
            "agent-driven commerce."
        )

        if st.button(
            "Run Merchant Readiness Test",
            key="run_readiness_test",
            use_container_width=True,
        ):

            from app.merchant.journey_simulator import (
                JourneySimulator,
                repair_and_retest,
            )

            from app.merchant.audit import (
                build_audit_record,
            )

            from app.merchant.readiness import (
                build_readiness_report,
            )

            simulator = JourneySimulator()

            audits = []


            # -------------------------------------------------
            # Scenario 1 — Happy Path
            # -------------------------------------------------

            journey = simulator.run(
                "I want shoes under ₹2000 "
                "with rating above 4",
                limit=1,
            )

            repair_result = repair_and_retest(
                journey
            )

            audit = build_audit_record(
                journey.request,
                journey,
                repair_result,
            )

            audits.append(
                audit
            )


            # -------------------------------------------------
            # Scenario 2 — Recoverable Data Defect
            # -------------------------------------------------

            journey = simulator.run(
                "I want wireless headphones under ₹3000 "
                "with rating above 4",
                limit=1,
                inject_missing_selling_price=True,
            )

            repair_result = repair_and_retest(
                journey
            )

            audit = build_audit_record(
                journey.request,
                journey,
                repair_result,
            )

            audits.append(
                audit
            )


            # -------------------------------------------------
            # Scenario 3 — Unfixable Requirement
            # -------------------------------------------------

            journey = simulator.run(
                "I want a shirt under ₹1",
                limit=1,
            )

            repair_result = repair_and_retest(
                journey
            )

            audit = build_audit_record(
                journey.request,
                journey,
                repair_result,
            )

            audits.append(
                audit
            )


            # -------------------------------------------------
            # Build Readiness Report
            # -------------------------------------------------

            report = build_readiness_report(
                audits
            )

            st.session_state[
                "merchant_audits"
            ] = audits

            st.session_state[
                "readiness_report"
            ] = report


    # =====================================================
    # READINESS RESULTS
    # =====================================================

    if "readiness_report" in st.session_state:

        report = st.session_state[
            "readiness_report"
        ]

        readiness = report[
            "readiness"
        ]


        # =================================================
        # READINESS OVERVIEW
        # =================================================

        with st.container(border=True):

            st.subheader(
                "📊 Readiness Overview"
            )

            st.caption(
                "Overall catalog readiness based on "
                "the controlled test scenarios."
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Readiness Score",
                    f"{readiness['score']:.0f}%"
                )

            with col2:

                st.metric(
                    "Scenarios Passed",
                    f"{readiness['passed']} / "
                    f"{readiness['total']}"
                )

            with col3:

                if readiness["ready"]:

                    st.success(
                        "AGENTREADY"
                    )

                else:

                    st.error(
                        "NOT AGENTREADY"
                    )


        # =================================================
        # SCENARIO DETAILS
        # =================================================

        st.subheader(
            "🧪 Readiness Test Cases"
        )

        st.caption(
            "Detailed results from each controlled scenario."
        )


        scenario_info = [

            {
                "title": "Happy Path",
                "icon": "🟢",
                "purpose": "Valid catalog data",
                "description": (
                    "Checks whether the agent can successfully "
                    "parse the request, find a suitable product, "
                    "rank it, and add it to the cart."
                ),
            },

            {
                "title": "Recoverable Data Defect",
                "icon": "🟡",
                "purpose": "Missing selling price",
                "description": (
                    "Tests whether AgentReady can detect a missing "
                    "selling price, restore it from the available "
                    "retail price, and successfully retest the product."
                ),
            },

            {
                "title": "Unfixable Constraint",
                "icon": "🔴",
                "purpose": "Unrealistic price requirement",
                "description": (
                    "Tests whether the system correctly identifies "
                    "a request that cannot be satisfied by the catalog."
                ),
            },

        ]


        for index, journey in enumerate(
            report["journeys"],
            start=1,
        ):

            audit = st.session_state[
                "merchant_audits"
            ][index - 1]

            info = scenario_info[
                index - 1
            ]


            with st.container(
                border=True
            ):

                # -----------------------------------------
                # Scenario Header
                # -----------------------------------------

                col1, col2 = st.columns(
                    [4, 1]
                )

                with col1:

                    st.markdown(
                        f"### {info['icon']} "
                        f"Scenario {index}: "
                        f"{info['title']}"
                    )

                    st.caption(
                        info["purpose"]
                    )

                with col2:

                    if journey["final_status"] == "PASS":

                        st.success(
                            "PASS"
                        )

                    else:

                        st.error(
                            "FAIL"
                        )


                # -----------------------------------------
                # What the Test Checks
                # -----------------------------------------

                st.write(
                    "**What this test checks**"
                )

                st.write(
                    info["description"]
                )


                # -----------------------------------------
                # Agent Request
                # -----------------------------------------

                st.write(
                    "**Agent Request**"
                )

                st.code(
                    journey["request"],
                    language=None,
                )


                # -----------------------------------------
                # Initial Test Result
                # -----------------------------------------

                st.write(
                    "**Initial Test Result**"
                )

                if journey["test_status"] == "PASS":

                    st.success(
                        "Initial journey passed successfully."
                    )

                else:

                    st.warning(
                        "Initial journey failed "
                        "and requires investigation."
                    )


                # -----------------------------------------
                # Diagnosis
                # -----------------------------------------

                diagnosis = audit.get(
                    "diagnosis"
                )

                if diagnosis:

                    st.write(
                        "**Diagnosis**"
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write(
                            f"**Failure Stage**  \n"
                            f"{diagnosis['stage']}"
                        )

                    with col2:

                        st.write(
                            f"**Failure Type**  \n"
                            f"{diagnosis['failure_type']}"
                        )

                    st.info(
                        f"**Why it failed:** "
                        f"{diagnosis['root_cause']}"
                    )

                    st.write(
                        f"**What is needed:** "
                        f"{diagnosis['recommended_action']}"
                    )

                    st.write(
                        f"**Automatically Fixable:** "
                        f"{'Yes' if diagnosis['fixable'] else 'No'}"
                    )

                else:

                    st.success(
                        "No defect detected. "
                        "The catalog satisfied this test."
                    )


                # -----------------------------------------
                # Automatic Fix
                # -----------------------------------------

                fix = audit.get(
                    "fix"
                )

                if fix and fix.get(
                    "applied"
                ):

                    st.write(
                        "**Automatic Fix**"
                    )

                    col1, col2, col3 = st.columns(3)

                    with col1:

                        st.write(
                            f"**Field**  \n"
                            f"`{fix['field']}`"
                        )

                    with col2:

                        st.write(
                            f"**Before**  \n"
                            f"`{fix['old_value']}`"
                        )

                    with col3:

                        st.write(
                            f"**After**  \n"
                            f"`{fix['new_value']}`"
                        )

                    st.success(
                        f"Fix applied: "
                        f"{fix['reason']}"
                    )


                # -----------------------------------------
                # Retest
                # -----------------------------------------

                retest = audit.get(
                    "retest"
                )

                if retest:

                    st.write(
                        "**Retest**"
                    )

                    if retest["final_status"] == "PASS":

                        st.success(
                            "✓ Retest passed — "
                            "the defect was successfully resolved."
                        )

                    else:

                        st.error(
                            "✗ Retest failed — "
                            "the issue could not be resolved."
                        )


                # -----------------------------------------
                # Final Decision
                # -----------------------------------------

                st.write(
                    "**Final Decision**"
                )

                if journey["final_status"] == "PASS":

                    st.success(
                        "✓ This scenario is considered ready."
                    )

                else:

                    st.error(
                        "✗ This scenario prevents the "
                        "catalog from being AgentReady."
                    )