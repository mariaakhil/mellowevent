/* Contact form: opens WhatsApp or the visitor's email app with the enquiry filled in */
(() => {
  'use strict';

  // Add the business details here to switch the form on.
  const CONTACT = {
    whatsapp: '', // digits with country code, e.g. 91XXXXXXXXXX
    email: ''
  };

  const form = document.getElementById('enquiry');
  const note = document.getElementById('form-note');
  const wanted = new URLSearchParams(location.search).get('service');
  if ([...form.elements.service.options].some((o) => o.value === wanted)) form.elements.service.value = wanted;

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const v = (name) => form.elements[name].value.trim();
    const text = [
      `Name: ${v('name')}`,
      `Phone: ${v('phone')}`,
      v('email') && `Email: ${v('email')}`,
      `Event: ${form.elements.service.selectedOptions[0].text}`,
      v('date') && `Date: ${v('date')}`,
      `Message: ${v('message')}`
    ].filter(Boolean).join('\n');

    if (CONTACT.whatsapp) {
      window.open(`https://wa.me/${CONTACT.whatsapp}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
      note.textContent = 'Opening WhatsApp. Press send there to complete your enquiry.';
    } else if (CONTACT.email) {
      location.href = `mailto:${CONTACT.email}?subject=${encodeURIComponent('Event enquiry')}&body=${encodeURIComponent(text)}`;
      note.textContent = 'Opening your email app. Press send there to complete your enquiry.';
    } else {
      note.textContent = 'Sorry, online enquiries are not switched on yet. Your message has not been sent.';
    }
  });
})();
