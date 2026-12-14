"""Nastavitve za gunicorn (Render). Ustvarjanje novega primera z AI ni časovno omejeno."""
timeout = 0   # 0 = brez omejitve (ustvarjanje primera ni časovno omejeno)
workers = 1      # igre so shranjene v pomnilniku, zato mora biti en proces
threads = 8      # več igralcev hkrati
