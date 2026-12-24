makeLesson("S425", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Hạn",
        3
      ],
      [
        "set",
        "Lần",
        0
      ],
      [
        "set",
        "Tránh",
        0
      ],
      [
        "set",
        "Mới",
        0
      ],
      [
        "say",
        "Chọn chai"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Dùng"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Dùng"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "repeat",
        4,
        [
          [
            "add",
            "Lần",
            1
          ],
          [
            "either",
            [
              ">",
              [
                "var",
                "Lần"
              ],
              [
                "var",
                "Hạn"
              ]
            ],
            [
              [
                "set",
                "Lần",
                1
              ],
              [
                "add",
                "Mới",
                1
              ],
              [
                "send",
                "Đổi"
              ]
            ],
            [
              [
                "add",
                "Tránh",
                1
              ]
            ]
          ],
          [
            "add",
            "i",
            1
          ]
        ]
      ],
      [
        "say",
        [
          "join",
          "Tránh ",
          [
            "var",
            "Tránh"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "receive",
        "Đổi"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Hạn",
    "Lần",
    "Tránh",
    "Mới",
    "i"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa",
    "i"
  ],
  "bugs": [
    {
      "path": [
        0,
        3
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Hạn",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Hạn": 3,
    "Lần": 1,
    "Tránh": 3,
    "Mới": 1,
    "Khóa": 1,
    "say": "Tránh 3",
    "x": -40,
    "startX": -40
  },
  "hint": "Hạn còn một:Đổi hạn dùng lại từ 3 thành 1.",
  "positions": [
    [
      -40,
      0
    ],
    [
      90,
      20
    ],
    [
      10,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    50
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Bạn nhỏ. Mỗi lần dùng chai cộng một. Còn trong hạn thì tính là chai đã tránh. Quá hạn thì đổi chai mới và đếm lại từ một.",
    "call": "Đếm số chai đã tránh dùng thêm",
    "alt": 4
  }
});
