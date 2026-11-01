(function () {
  'use strict';

  function initContactForm(formId, btnTextId, btnIconId, modalId, modalContentId, subject) {
    var form = document.getElementById(formId);
    if (!form) return;

    var btnText = document.getElementById(btnTextId);
    var btnIcon = document.getElementById(btnIconId);
    var modal = document.getElementById(modalId);
    var modalContent = document.getElementById(modalContentId);
    var originalText = btnText ? btnText.innerText : '';

    form.addEventListener('submit', async function (e) {
      e.preventDefault();

      if (btnText) btnText.innerText = 'Sending...';
      if (btnIcon) btnIcon.className = 'fa-solid fa-circle-notch fa-spin text-xs';

      var formData = new FormData(form);
      if (subject) {
        formData.append('subject', subject);
      }

      try {
        var response = await fetch('https://api.web3forms.com/submit', {
          method: 'POST',
          body: formData
        });

        if (response.ok) {
          if (btnText) btnText.innerText = 'Sent Successfully!';
          if (btnIcon) btnIcon.className = 'fa-solid fa-check text-xs text-green-600';
          form.reset();

          if (modal && modalContent) {
            modal.classList.remove('opacity-0', 'pointer-events-none');
            modalContent.classList.remove('scale-90');
            modalContent.classList.add('scale-100');

            setTimeout(function () {
              modal.classList.add('opacity-0', 'pointer-events-none');
              modalContent.classList.remove('scale-100');
              modalContent.classList.add('scale-90');
            }, 3000);
          }
        } else {
          if (btnText) btnText.innerText = 'Failed. Try Again.';
          if (btnIcon) btnIcon.className = 'fa-solid fa-xmark text-xs text-red-600';
        }
      } catch (error) {
        if (btnText) btnText.innerText = 'Error. Try Again.';
        if (btnIcon) btnIcon.className = 'fa-solid fa-xmark text-xs text-red-600';
      }

      setTimeout(function () {
        if (btnText) btnText.innerText = originalText;
        if (btnIcon) btnIcon.className = 'fa-solid fa-paper-plane text-xs';
      }, 3000);
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    // Homepage contact form
    initContactForm(
      'contact-form',
      'submit-btn-text',
      'submit-btn-icon',
      'success-modal',
      'success-modal-content'
    );

    // Links page contact form
    initContactForm(
      'links-form',
      'links-btn-text',
      'links-btn-icon',
      'success-modal',
      'success-modal-content',
      'New enquiry from va7.dev/links'
    );
  });
})();
