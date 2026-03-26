from playwright.sync_api import sync_playwright
import time


def test_register_and_buy():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Ver ejecución
        page = browser.new_page()

        # =========================
        # 1. ABRIR WEB
        # =========================
        page.goto("https://demowebshop.tricentis.com/")

        # =========================
        # 2. REGISTRO
        # =========================
        page.click("text=Register")

        page.click("#gender-male")

        page.fill("#FirstName", "Johan")
        page.fill("#LastName", "Corpus")

        email = f"johan{int(time.time())}@mail.com"
        page.fill("#Email", email)

        page.fill("#Password", "Password123*")
        page.fill("#ConfirmPassword", "Password123*")

        page.click("#register-button")

        # Validación registro
        assert "Your registration completed" in page.inner_text("body")

        page.click("text=Continue")

        # =========================
        # 3. COMPRA PRODUCTO
        # =========================
        page.click("text=Books")
        page.click("text=Computing and Internet")
        page.click("input[value='Add to cart']")

        page.click(".ico-cart")

        page.check("#termsofservice")
        page.click("#checkout")

        # =========================
        # 4. CHECKOUT
        # =========================
        page.click("input[onclick='Billing.save()']")
        page.click("input[onclick='Shipping.save()']")
        page.click("input[onclick='ShippingMethod.save()']")

        # =========================
        # 5. PAGO
        # =========================
        page.click("#paymentmethod_2")
        page.click("input[onclick='PaymentMethod.save()']")

        page.select_option("#CreditCardType", label="Visa")
        page.fill("#CardholderName", "Barbara Gordon")
        page.fill("#CardNumber", "4485564059489345")
        page.select_option("#ExpireMonth", "04")
        page.select_option("#ExpireYear", "2039")
        page.fill("#CardCode", "123")

        page.click("input[onclick='PaymentInfo.save()']")
        page.click("input[onclick='ConfirmOrder.save()']")

        # =========================
        # 6. VALIDACIÓN FINAL
        # =========================
        assert "your orden has been successfully processed" in page.inner_text("body")

        print("✅ COMPRA EXITOSA")

        browser.close()