from django.shortcuts import render , redirect , HttpResponseRedirect
from django.contrib.auth.hashers import  check_password
from django.utils.http import url_has_allowed_host_and_scheme
from store.models.customer import Customer
from django.views import View


class Login(View):
    def get(self, request):
        return render (request, 'login.html', {'return_url': request.GET.get('return_url', '')})

    def post(self, request):
        email = request.POST.get ('email')
        password = request.POST.get ('password')
        return_url = request.POST.get('return_url') or request.session.get('return_url', '')
        customer = Customer.get_customer_by_email (email)
        error_message = None
        if customer:
            flag = check_password (password, customer.password)
            if flag:
                request.session['customer'] = customer.id

                # Only redirect to a safe, same-host URL.
                if return_url and url_has_allowed_host_and_scheme(return_url, allowed_hosts={request.get_host()}):
                    return HttpResponseRedirect(return_url)
                return redirect ('homepage')
            else:
                error_message = 'Invalid !!'
        else:
            error_message = 'Invalid !!'

        return render (request, 'login.html', {'error': error_message, 'return_url': return_url})

def logout(request):
    if request.method != 'POST':
        return redirect('login')
    request.session.clear()
    return redirect('login')
