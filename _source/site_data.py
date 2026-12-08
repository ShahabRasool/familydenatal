"""Everything about the practice that is not page text: contact details, menus, doctors, cases.

Change a phone number, opening hour or menu link here, then run `npm run build`.
"""

# --- Contact details -------------------------------------------------------

SITE_NAME = "Family Dentistry of Buckeye"
SITE_URL = "https://familydentistryofbuckeye.com/"
PHONE = '(623) 386-3333'
PHONE_LINK = 'tel:+16233863333'
FAX = "623-386-3544"
EMAIL = 'info@familydentistryofbuckeye.com'
STREET = "1300 S Watson Rd Suite #A-100"
CITY = "Buckeye, AZ 85326"

# --- Links to other websites -----------------------------------------------

SCHEDULER_URL = 'https://s.hsone.io/Yee4Ers7Bm'
PAYMENT_URL = 'https://pay.balancecollect.com/m/fdbuckeye'
MAP_URL = 'https://maps.app.goo.gl/rn2cECpJNWdkKJxK7'
MAP_EMBED_URL = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3329.5446495563206!2d-112.56397311767839!3d33.43511400479788!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x872b3589164792d3%3A0x839a6a920b69dcf2!2sFamily%20Dentistry%20of%20Buckeye!5e0!3m2!1sen!2sph!4v1721182661548!5m2!1sen!2sph'
FACEBOOK_URL = 'https://www.facebook.com/buckeyedentist/'
YELP_URL = 'https://www.yelp.com/biz/family-dentistry-buckeye-buckeye'
GOOGLE_READ_REVIEWS_URL = 'https://www.google.com/search?q=Family+Dentistry+of+Buckeye+1300+S+Watson+Rd+Suite+%23A-100+Buckeye%2C+AZ+85326#lrd=0x872b3589164792d3:0x839a6a920b69dcf2,1,,,,'
GOOGLE_WRITE_REVIEW_URL = 'https://www.google.com/search?q=Family+Dentistry+of+Buckeye+1300+S+Watson+Rd+Suite+%23A-100+Buckeye%2C+AZ+85326#lrd=0x872b3589164792d3:0x839a6a920b69dcf2,3,,,,'

# --- Opening hours ---------------------------------------------------------

HOURS = [('Monday', '8:00 AM – 5:00 PM'),
 ('Tuesday', '8:00 AM – 5:00 PM'),
 ('Wednesday', '7:00 AM – 4:00 PM'),
 ('Thursday', '7:00 AM – 4:00 PM'),
 ('Friday', '7:00 AM – 4:00 PM'),
 ('Saturday', 'By appointment only')]

# --- Menus: (label, page path) ---------------------------------------------

PROCEDURE_GROUPS = [{'title': 'Cleanings & Prevention',
  'path': 'procedures/cleanings-prevention',
  'pages': [('Dental Exams & Cleanings', 'procedures/cleanings-prevention/dental-exams-cleanings'),
            ('Dental X-Rays', 'procedures/cleanings-prevention/dental-x-rays'),
            ('Home Care', 'procedures/cleanings-prevention/home-care'),
            ('How to Properly Brush & Floss',
             'procedures/cleanings-prevention/how-to-properly-brush-floss')]},
 {'title': 'Cosmetic Dentistry',
  'path': 'procedures/cosmetic-dentistry',
  'pages': [('Composite Fillings', 'procedures/cosmetic-dentistry/composite-fillings'),
            ('Porcelain Crowns (Caps)', 'procedures/cosmetic-dentistry/porcelain-crows-caps'),
            ('Porcelain Fixed Bridges', 'procedures/cosmetic-dentistry/porcelain-fixed-bridges'),
            ('Porcelain Veneers', 'procedures/cosmetic-dentistry/porcelain-veneers'),
            ('Tooth Whitening', 'procedures/cosmetic-dentistry/tooth-whitening')]},
 {'title': 'Restorations',
  'path': 'procedures/restorations',
  'pages': [('Dental Implants', 'procedures/restorations/dental-implants'),
            ('Composite Fillings', 'procedures/restorations/composite-fillings'),
            ('Crowns (Caps)', 'procedures/restorations/crowns-caps'),
            ('Dentures & Partial Dentures', 'procedures/restorations/dentures-partial-dentures'),
            ('Fixed Bridges', 'procedures/restorations/fixed-bridges'),
            ('Root Canal Therapy', 'procedures/restorations/root-canal-therapy')]},
 {'title': 'Periodontal Disease',
  'path': 'procedures/periodontal-disease',
  'pages': [('What is Gum Disease?', 'procedures/periodontal-disease/what-is-periodontal-gum-disease'),
            ('Diagnosis', 'procedures/periodontal-disease/diagnosis'),
            ('Treatment', 'procedures/periodontal-disease/treatment'),
            ('Maintenance', 'procedures/periodontal-disease/maintenance')]}]

PRACTICE_LINKS = [('Meet the Doctors', 'meet-the-doctors'),
 ('Our Philosophy', 'our-philosophy'),
 ('Smile Gallery', 'smile-gallery'),
 ('Reviews', 'reviews')]

OFFICE_LINKS = [('Home', ''),
 ('Meet the Doctors', 'meet-the-doctors'),
 ('Our Philosophy', 'our-philosophy'),
 ('Smile Gallery', 'smile-gallery'),
 ('Reviews', 'reviews'),
 ('Contact Us', 'contact')]

PATIENT_LINKS = [('FAQs', 'faqs'),
 ('Dental Videos', 'dental-videos'),
 ('Patient Forms', 'patient-forms'),
 ('Payment Options', 'payment-options'),
 ('CareCredit', 'carecredit'),
 ('Refer a Friend', 'refer-a-friend'),
 ('Join Our Team', 'join-our-team'),
 ('Links', 'links')]

# --- Doctors ---------------------------------------------------------------

DOCTORS = [{'name': 'Dr. Keith Norton',
  'path': 'meet-the-doctors/meet-dr-norton',
  'photo': 'dr-keith-norton-photo.jpg',
  'degree': 'DDS, Northwestern University',
  'summary': 'Over 23 years in dentistry, with a focus on dental implants, endodontics and oral surgery.'},
 {'name': 'Dr. Tony Schicktanz',
  'path': 'meet-the-doctors/meet-dr-schicktanz',
  'photo': 'Dr.-Tony-Schicktanz.jpeg',
  'degree': 'DDS, University of Colorado',
  'summary': 'Skilled in dental implants, surgical extractions and dentures, and a Certified Invisalign '
             'Provider.'},
 {'name': 'Dr. Tram Nguyen',
  'path': 'meet-the-doctors/meet-dr-nguyen',
  'photo': '745cf5f5-5e9e-478d-8032-06eb9a9af8b4_lg.jpg',
  'degree': 'DDS',
  'summary': 'Part of the Family Dentistry of Buckeye team.'}]

# --- Smile gallery ---------------------------------------------------------

CASES = [{'title': 'All-porcelain crown',
  'photos': [('d6b72cff-f25f-4e4c-8b63-65aac98654f5_lg.jpg', '442c461e-fbca-4f6a-a9d4-fdf0d4f5255b_lg.jpg')],
  'before': 'Front (left) central tooth has a poor restoration. Does not look natural and is not contoured '
            'properly to match the gumline of the rest of the teeth.',
  'after': 'Replaced with an all-porcelain crown (no metal). Tooth is now contoured to match the rest of the '
           'gumline. Restored tooth looks very natural and matches the shape and color of the patient’s '
           'teeth.',
  'tags': ['porcelain', 'crowns']},
 {'title': 'Upper arch rehabilitation',
  'photos': [('c295730b-3231-4916-9ad8-8013aa462e96_lg.jpg', 'ef5e50fc-5020-4f9f-a0eb-2fb7d5c0c76a_lg.jpg')],
  'before': 'Patient presents with upper anterior teeth that are stained, incisal edges (tooth edge) are '
            'worn down and chipped, and gumline recession is present.',
  'after': 'Smile restored with placement of 8 upper all-porcelain crowns (caps). Gumline and incisal edges '
           'are now uniform. Patient now has longer, better shaped teeth to enhance the smile line and aid '
           'in chewing/biting function.',
  'tags': ['porcelain']},
 {'title': 'Single tooth replacement',
  'photos': [('Before-Single-Tooth-Replacement.jpg', 'After-Single-Tooth-Replacement.jpg')],
  'before': 'Patient needs a single tooth replacement of one upper central incisor.',
  'after': 'Smile and function restored with a single implant and an all-porcelain crown (cap) that fits '
           'securely over the implant.',
  'tags': ['porcelain', 'crowns', 'implants']},
 {'title': 'Upper and lower arch rehabilitation',
  'photos': [('Before.jpg', 'After.jpg'),
             ('Before-Upper-and-Lower-Arch-Rehabilitatio.jpg',
              'After-Upper-and-Lower-Arch-Rehabilitatio.jpg')],
  'before': 'Patient needs upper and lower arch rehabilitation.',
  'after': 'Great smile, chewing function, and facial tissue support possible with an upper denture that is '
           'supported with implants and lower implants and crowns.',
  'tags': ['porcelain', 'crowns', 'implants', 'dentures']}]

# Which cases each gallery page shows. An empty list means all of them.
GALLERY_TAGS = {'smile-gallery': [],
 'smile-gallery/cosmetic-dentistry': ['porcelain'],
 'smile-gallery/cosmetic-dentistry/porcelain-crowns-caps': ['porcelain'],
 'smile-gallery/restorations': ['crowns', 'dentures'],
 'smile-gallery/restorations/crowns-caps': ['crowns'],
 'smile-gallery/restorations/dentures-partial-dentures': ['dentures'],
 'smile-gallery/other-procedures': ['implants'],
 'smile-gallery/other-procedures/dental-implants': ['implants']}

GALLERY_FILTERS = [
    ("All cases", "smile-gallery"),
    ("Porcelain crowns", "smile-gallery/cosmetic-dentistry/porcelain-crowns-caps"),
    ("Crowns", "smile-gallery/restorations/crowns-caps"),
    ("Dentures", "smile-gallery/restorations/dentures-partial-dentures"),
    ("Implants", "smile-gallery/other-procedures/dental-implants"),
]

# --- Icons: the shapes inside each 24x24 SVG -------------------------------

ICONS = {'calendar': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v5m10-5v5M3 11h18m-13 4h2m4 '
             '0h2"/>',
 'pin': '<path d="M19 10c0 5-7 11-7 11S5 15 5 10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2.3"/>',
 'phone': '<path d="m7 3 3 5-2.3 2.1a13 13 0 0 0 6.1 6.1L16 14l5 3-1.1 3.1c-.4 1-1.7 1.3-2.8 1C10 19.5 4.5 '
          '14 2.9 6.9c-.3-1.1 0-2.4 1-2.8Z"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 2"/>',
 'chevron': '<path d="m7 10 5 5 5-5"/>',
 'tooth': '<path d="M12 5C8 2 3 4 3.5 9c.2 2.8 1.8 4.8 2.4 8.2.5 2.7 2.2 4.8 3.3 2 .9-2.2 1-5.4 2.8-5.4s1.9 '
          '3.2 2.8 5.4c1.1 2.8 2.8.7 3.3-2 .6-3.4 2.2-5.4 2.4-8.2C21 4 16 2 12 5Zm0 0 2.4 1.3"/>',
 'sparkles': '<path d="m10 3 1.9 5.8L18 11l-6.1 2.2L10 19l-2-5.8L2 11l6-2.2L10 3Zm9 11 .9 2.9L23 18l-3.1 '
             '1.1L19 22l-1-2.9-3-1.1 3-1.1L19 14Z"/>',
 'shield': '<path d="M12 2.5c2.5 2 5.7 3.1 8 3.5v5.5c0 4.6-4.1 8.2-8 10-3.9-1.8-8-5.4-8-10V6c2.3-.4 5.5-1.5 '
           '8-3.5Z"/><path d="m8.5 12 2.4 2.4 4.7-5"/>',
 'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>'}
