# Contact form (Fluent Forms)

The Contact page holds the shortcode `[fluentform id="1"]`. Build the form in Fluent Forms, then change the ID in the shortcode if yours is not 1 (Pages, Contact, edit the Custom HTML block).

## Fields (in this order)

| Label | Type | Name attribute | Required |
|---|---|---|---|
| Name | Text | `name` | Yes |
| Work email | Email | `email` | Yes |
| Company | Text | `company` | No |
| Country | Text (or Country list) | `country` | No |
| What do you need? | Dropdown | `need` | No |
| Message | Textarea | `message` | Yes |

Dropdown options: Add engineers, Build software, White-label for my agency, Workplace monitoring, Inventory or complaint system, Other.

Put Name and Work email side by side (two columns) and Company and Country side by side, to match the design.

## Settings

- **Button text:** Send message
- **Confirmation:** redirect to `/thank-you/` (that page is set to noindex)
- **Email notification:** to the address that should receive enquiries. Use the SMTP plugin so mail is delivered.
- **Spam protection:** turn on the honeypot and, if you want it, reCAPTCHA or Turnstile.
- **Note under the button** (Fluent Forms, Custom HTML field): We use your details only to reply to you. See our privacy policy.

The theme already styles Fluent Forms fields, buttons, errors and the success message to match the site.
