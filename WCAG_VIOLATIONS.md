# WCAG Violations Checked by the System

This document lists all WCAG (Web Content Accessibility Guidelines) violations that the system checks using the Axe-core accessibility testing engine.

## Overview

The system uses **Axe-core** to automatically detect accessibility violations against **WCAG 2.1 Level A and Level AA** standards. Axe-core checks over 50 different accessibility rules covering various aspects of web accessibility.

## Violation Categories

Violations are categorized by impact level:
- **Critical**: Blocks users from accessing content
- **Serious**: Significantly impacts accessibility
- **Moderate**: Some impact on accessibility
- **Minor**: Minor accessibility issues

## Complete List of WCAG Violations Checked

### 1. Perceivable Content

#### 1.1 Text Alternatives

**`image-alt` - Images must have alternate text**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Ensures `<img>` elements have alternate text
- **Impact**: Critical/Serious
- **Checks**: Missing `alt` attribute, empty `alt` on informative images, decorative images without `alt=""`

**`image-redundant-alt` - Alternative text of images should not be repeated as text**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Alt text should not duplicate nearby text
- **Impact**: Moderate
- **Checks**: Redundant alt text that repeats visible text

**`object-alt` - `<object>` elements must have alternate text**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Object elements need accessible names
- **Impact**: Serious
- **Checks**: Missing accessible name for object elements

**`input-image-alt` - Image buttons must have alternate text**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Image input buttons need alt text
- **Impact**: Critical
- **Checks**: Missing `alt` attribute on `<input type="image">`

#### 1.2 Time-based Media

**`video-caption` - `<video>` elements must have captions**
- **WCAG Rule**: 1.2.2 (Level A)
- **Description**: Videos need captions for audio content
- **Impact**: Serious
- **Checks**: Missing captions or track elements

#### 1.3 Adaptable Content

**`document-title` - Documents must have `<title>` element to aid in navigation**
- **WCAG Rule**: 2.4.2 (Level A)
- **Description**: Pages must have descriptive titles
- **Impact**: Serious
- **Checks**: Missing or empty `<title>` element

**`html-has-lang` - `<html>` element must have a lang attribute**
- **WCAG Rule**: 3.1.1 (Level A)
- **Description**: HTML must declare language
- **Impact**: Serious
- **Checks**: Missing `lang` attribute on `<html>` element

**`html-lang-valid` - `<html>` element must have a valid value for the lang attribute**
- **WCAG Rule**: 3.1.1 (Level A)
- **Description**: Language attribute must be valid
- **Impact**: Moderate
- **Checks**: Invalid language codes

**`valid-lang` - Lang attribute must have a valid value**
- **WCAG Rule**: 3.1.1 (Level A)
- **Description**: Language attributes must be valid
- **Impact**: Moderate
- **Checks**: Invalid language codes on elements

**`page-has-heading-one` - Page must contain a level-one heading**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Pages should have an h1 heading
- **Impact**: Moderate
- **Checks**: Missing h1 element

**`heading-order` - Heading levels should only increase by one**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Headings must follow logical order
- **Impact**: Moderate
- **Checks**: Skipped heading levels (e.g., h1 to h3)

**`landmark-one-main` - Page must have one main landmark**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Pages should have one main content area
- **Impact**: Moderate
- **Checks**: Missing or multiple `<main>` elements

**`region` - All page content should be contained by landmarks**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Content should be in semantic regions
- **Impact**: Moderate
- **Checks**: Content outside landmark regions

#### 1.4 Distinguishable Content

**`color-contrast` - Elements must have sufficient color contrast**
- **WCAG Rule**: 1.4.3 (Level AA)
- **Description**: Text must meet contrast ratio requirements
- **Impact**: Critical/Serious
- **Checks**: 
  - Normal text: 4.5:1 contrast ratio
  - Large text (18pt+): 3:1 contrast ratio
  - UI components: 3:1 contrast ratio

**`color-contrast-enhanced` - Elements must have sufficient color contrast (Enhanced)**
- **WCAG Rule**: 1.4.6 (Level AAA)
- **Description**: Enhanced contrast requirements
- **Impact**: Moderate
- **Checks**: Higher contrast ratios for AAA compliance

### 2. Operable Interface

#### 2.1 Keyboard Accessible

**`keyboard` - Elements must be keyboard accessible**
- **WCAG Rule**: 2.1.1 (Level A)
- **Description**: All functionality must be keyboard accessible
- **Impact**: Critical
- **Checks**: Elements that cannot be reached via keyboard

**`focus-order-semantics` - Elements in the focus order need to have an appropriate role**
- **WCAG Rule**: 2.4.3 (Level A)
- **Description**: Focusable elements need proper roles
- **Impact**: Serious
- **Checks**: Focusable elements without appropriate ARIA roles

**`tabindex` - Elements should not have tabindex greater than zero**
- **WCAG Rule**: 2.4.3 (Level A)
- **Description**: Avoid positive tabindex values
- **Impact**: Moderate
- **Checks**: `tabindex > 0` which disrupts natural tab order

#### 2.2 Enough Time

**`meta-refresh` - `<meta http-equiv="refresh">` should not be used**
- **WCAG Rule**: 2.2.1 (Level A)
- **Description**: Avoid automatic page refreshes
- **Impact**: Serious
- **Checks**: Meta refresh tags

#### 2.3 Seizures and Physical Reactions

**`blink` - `<blink>` elements are deprecated and must not be used**
- **WCAG Rule**: 2.3.1 (Level A)
- **Description**: Avoid blinking content
- **Impact**: Serious
- **Checks**: Blink elements or CSS animations that blink

#### 2.4 Navigable

**`bypass` - Page must have means to bypass repeated blocks**
- **WCAG Rule**: 2.4.1 (Level A)
- **Description**: Skip links or landmarks needed
- **Impact**: Serious
- **Checks**: Missing skip links or main landmark

**`link-name` - Links must have discernible text**
- **WCAG Rule**: 2.4.4 (Level A)
- **Description**: Links must have accessible names
- **Impact**: Critical
- **Checks**: 
  - Empty links
  - Links with only images (missing alt)
  - Links with only icons (missing aria-label)

**`link-in-text-block` - Links should be contained in a block**
- **WCAG Rule**: 2.4.4 (Level A)
- **Description**: Links should be properly contained
- **Impact**: Moderate
- **Checks**: Link structure issues

**`heading` - Headings must not be empty**
- **WCAG Rule**: 2.4.6 (Level AA)
- **Description**: Headings must have text content
- **Impact**: Serious
- **Checks**: Empty heading elements

**`identical-links-same-purpose` - Links with the same name must have a similar purpose**
- **WCAG Rule**: 2.4.4 (Level A)
- **Description**: Links with same text should go to same place
- **Impact**: Moderate
- **Checks**: Inconsistent link destinations

**`page-has-main` - Page must contain main landmark**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Main content area required
- **Impact**: Moderate
- **Checks**: Missing `<main>` element

**`landmark-no-duplicate-contentinfo` - Page should not contain more than one contentinfo landmark**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Only one footer/contentinfo per page
- **Impact**: Moderate
- **Checks**: Multiple footer/contentinfo landmarks

**`landmark-no-duplicate-banner` - Page should not contain more than one banner landmark**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Only one header/banner per page
- **Impact**: Moderate
- **Checks**: Multiple header/banner landmarks

**`landmark-unique` - Ensures landmarks are unique**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Landmarks should be unique
- **Impact**: Moderate
- **Checks**: Duplicate landmark roles

### 3. Understandable Information

#### 3.1 Readable

**`meta-viewport` - Zooming and scaling must not be disabled**
- **WCAG Rule**: 1.4.4 (Level AA)
- **Description**: Users must be able to zoom
- **Impact**: Critical
- **Checks**: `user-scalable=no` in viewport meta tag

#### 3.2 Predictable

**`button-name` - Buttons must have discernible text**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Buttons need accessible names
- **Impact**: Critical
- **Checks**: 
  - Empty buttons
  - Buttons with only icons (missing aria-label)
  - Image buttons without alt text

**`form-field-multiple-labels` - Form field must not have multiple label elements**
- **WCAG Rule**: 3.3.2 (Level A)
- **Description**: Form fields should have single label
- **Impact**: Moderate
- **Checks**: Multiple label elements for same field

**`label` - Form elements must have labels**
- **WCAG Rule**: 3.3.2 (Level A)
- **Description**: Form inputs need associated labels
- **Impact**: Critical
- **Checks**: 
  - Missing `<label>` elements
  - Missing `aria-label` or `aria-labelledby`
  - Missing `title` attribute

**`select-name` - Select element must have an accessible name**
- **WCAG Rule**: 3.3.2 (Level A)
- **Description**: Select dropdowns need labels
- **Impact**: Critical
- **Checks**: Missing label for `<select>` elements

**`textarea` - `<textarea>` element must have an accessible name**
- **WCAG Rule**: 3.3.2 (Level A)
- **Description**: Textareas need labels
- **Impact**: Critical
- **Checks**: Missing label for `<textarea>` elements

**`input-button-name` - Input buttons must have discernible text**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Input buttons need accessible names
- **Impact**: Critical
- **Checks**: Missing value or aria-label on input buttons

**`input-image-alt` - Image buttons must have alternate text**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Image input buttons need alt text
- **Impact**: Critical
- **Checks**: Missing alt attribute

**`frame-title` - Frames must have an accessible name**
- **WCAG Rule**: 2.4.1 (Level A)
- **Description**: Frames need titles
- **Impact**: Critical
- **Checks**: Missing `title` attribute on `<frame>` or `<iframe>`

**`frame-title-unique` - Frames must have a unique title attribute**
- **WCAG Rule**: 2.4.1 (Level A)
- **Description**: Frame titles must be unique
- **Impact**: Moderate
- **Checks**: Duplicate frame titles

**`aria-hidden-focus` - Elements with aria-hidden must not contain focusable elements**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Hidden elements shouldn't be focusable
- **Impact**: Critical
- **Checks**: Focusable elements inside `aria-hidden="true"` containers

**`aria-hidden-body` - aria-hidden='true' must not be on the document body**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Body should not be hidden
- **Impact**: Critical
- **Checks**: `aria-hidden` on body element

**`aria-input-field-name` - ARIA input fields must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA inputs need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on ARIA input fields

**`aria-meter-name` - ARIA meter elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Meter elements need accessible names
- **Impact**: Serious
- **Checks**: Missing accessible name on `<meter>` elements

**`aria-progressbar-name` - ARIA progressbar elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Progress bars need accessible names
- **Impact**: Serious
- **Checks**: Missing accessible name on progress bars

**`aria-slider-name` - ARIA slider elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Sliders need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on sliders

**`aria-spinbutton-name` - ARIA spinbutton elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Spinbuttons need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on spinbuttons

**`aria-switch-name` - ARIA switch elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Switches need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on switches

**`aria-tabindex` - Elements with aria-activedescendant must be tabbable**
- **WCAG Rule**: 2.1.1 (Level A)
- **Description**: Elements with activedescendant must be focusable
- **Impact**: Critical
- **Checks**: Missing tabindex on elements with activedescendant

**`aria-toggle-field-name` - ARIA toggle fields must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Toggle fields need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on toggle fields

**`aria-tooltip-name` - ARIA tooltip elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Tooltips need accessible names
- **Impact**: Moderate
- **Checks**: Missing accessible name on tooltips

**`aria-treeitem-name` - ARIA treeitem elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Tree items need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on tree items

**`definition-list` - `<dl>` elements must only directly contain properly-ordered `<dt>` and `<dd>` groups**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Definition lists must be properly structured
- **Impact**: Moderate
- **Checks**: Invalid structure in definition lists

**`dlitem` - Definition list items must be wrapped in `<dl>` element**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Definition list items need proper parent
- **Impact**: Moderate
- **Checks**: Orphaned `<dt>` or `<dd>` elements

**`list` - `<ul>` and `<ol>` must only directly contain `<li>` elements**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Lists must be properly structured
- **Impact**: Moderate
- **Checks**: Invalid elements inside lists

**`listitem` - `<li>` elements must be contained in a `<ul>` or `<ol>`**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: List items need proper parent
- **Impact**: Moderate
- **Checks**: Orphaned `<li>` elements

**`role-img-alt` - Elements with role="img" must have an accessible name**
- **WCAG Rule**: 1.1.1 (Level A)
- **Description**: Image roles need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on role="img"

**`scope-value` - scope attribute should be used correctly**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Table scope attributes must be valid
- **Impact**: Moderate
- **Checks**: Invalid scope values

**`table-duplicate-name` - Tables must have unique accessible names**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Tables should have unique names
- **Impact**: Moderate
- **Checks**: Duplicate table accessible names

**`td-headers-attr` - Table cells must have headers when appropriate**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Table cells should reference headers
- **Impact**: Moderate
- **Checks**: Missing headers attribute on table cells

**`th-has-data-cells` - Table headers in a data table must refer to data cells**
- **WCAG Rule**: 1.3.1 (Level A)
- **Description**: Table headers must be associated with data cells
- **Impact**: Moderate
- **Checks**: Headers without associated data cells

### 4. Robust Content

#### 4.1 Compatible

**`aria-allowed-attr` - ARIA attributes must conform to valid values**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA attributes must be valid
- **Impact**: Critical
- **Checks**: Invalid ARIA attribute values

**`aria-command-name` - ARIA commands must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA commands need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on ARIA commands

**`aria-dialog-name` - ARIA dialog elements must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Dialogs need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on dialogs

**`aria-menu-button-name` - ARIA menu button must have an accessible name**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Menu buttons need accessible names
- **Impact**: Critical
- **Checks**: Missing accessible name on menu buttons

**`aria-required-attr` - Required ARIA attributes must be provided**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: Required ARIA attributes must be present
- **Impact**: Critical
- **Checks**: Missing required ARIA attributes

**`aria-required-children` - Certain ARIA roles must contain required children**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA roles must have required child elements
- **Impact**: Critical
- **Checks**: Missing required children in ARIA roles

**`aria-required-parent` - Certain ARIA roles must be contained by particular parents**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA roles must have proper parent elements
- **Impact**: Critical
- **Checks**: ARIA roles without proper parent

**`aria-roles` - ARIA roles used must conform to valid values**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA roles must be valid
- **Impact**: Critical
- **Checks**: Invalid ARIA role values

**`aria-text` - ARIA text and labels must be accessible**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA text must be accessible
- **Impact**: Critical
- **Checks**: Inaccessible ARIA text

**`aria-valid-attr-value` - ARIA attributes must have valid values**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA attribute values must be valid
- **Impact**: Critical
- **Checks**: Invalid ARIA attribute values

**`aria-valid-attr` - ARIA attributes must conform to valid names**
- **WCAG Rule**: 4.1.2 (Level A)
- **Description**: ARIA attributes must be valid
- **Impact**: Critical
- **Checks**: Invalid ARIA attribute names

**`duplicate-id` - IDs used in ARIA and labels must be unique**
- **WCAG Rule**: 4.1.1 (Level A)
- **Description**: Element IDs must be unique
- **Impact**: Critical
- **Checks**: Duplicate ID values

**`duplicate-id-active` - IDs used in ARIA attributes must be unique**
- **WCAG Rule**: 4.1.1 (Level A)
- **Description**: ARIA reference IDs must be unique
- **Impact**: Critical
- **Checks**: Duplicate IDs referenced by ARIA

**`duplicate-id-aria` - IDs used in ARIA and labels must be unique**
- **WCAG Rule**: 4.1.1 (Level A)
- **Description**: IDs referenced by ARIA must exist and be unique
- **Impact**: Critical
- **Checks**: Duplicate or missing IDs in ARIA references

## Summary Statistics

The system checks for violations across **4 main WCAG principles**:

1. **Perceivable** - Information must be presentable to users in ways they can perceive
2. **Operable** - Interface components must be operable
3. **Understandable** - Information and UI operation must be understandable
4. **Robust** - Content must be robust enough for various assistive technologies

### Total Rules Checked

- **Level A Rules**: ~30+ rules
- **Level AA Rules**: ~15+ rules
- **Total Axe-core Rules**: 50+ accessibility rules

## Impact Levels

- **Critical**: Blocks users from accessing content (e.g., missing alt text, keyboard inaccessible)
- **Serious**: Significantly impacts accessibility (e.g., poor contrast, missing labels)
- **Moderate**: Some impact on accessibility (e.g., heading order, landmark structure)
- **Minor**: Minor accessibility issues (e.g., redundant alt text)

## How Violations Are Detected

1. **Page Rendering**: System renders the page in a headless browser (Playwright)
2. **DOM Analysis**: Axe-core analyzes the fully rendered DOM
3. **Rule Matching**: Each rule checks specific accessibility requirements
4. **Violation Reporting**: Detected violations are reported with:
   - Rule ID and description
   - Impact level
   - Affected HTML elements
   - CSS selectors
   - Fix recommendations

## Additional Checks

Beyond WCAG violations, the system also checks for:

- **Best Practices**: Common accessibility best practices
- **HTML Validity**: Proper HTML structure and semantics
- **ARIA Usage**: Correct implementation of ARIA attributes
- **Keyboard Navigation**: Full keyboard accessibility
- **Screen Reader Compatibility**: Proper semantic markup

## References

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [Axe-core Rules](https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md)
- [WebAIM WCAG Checklist](https://webaim.org/standards/wcag/checklist)

## Notes

- The system checks against **WCAG 2.1 Level A and AA** standards
- Some rules may have different impact levels depending on context
- Not all violations can be automatically detected (manual testing may be required)
- The system focuses on technical violations that can be programmatically detected

