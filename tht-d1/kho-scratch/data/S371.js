makeLesson("S371", {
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
        "Yêu",
        1
      ],
      [
        "set",
        "Tầng",
        0
      ],
      [
        "wipe",
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "push",
        1,
        "Dãy"
      ],
      [
        "push",
        2,
        "Dãy"
      ],
      [
        "say",
        "Chọn màu"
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
            "Nhặt"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Nhặt"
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
            "if",
            [
              "=",
              [
                "item",
                [
                  "var",
                  "i"
                ],
                "Dãy"
              ],
              [
                "var",
                "Yêu"
              ]
            ],
            [
              [
                "add",
                "Tầng",
                1
              ],
              [
                "set",
                "Yêu",
                [
                  "-",
                  3,
                  [
                    "var",
                    "Yêu"
                  ]
                ]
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
          "Tầng ",
          [
            "var",
            "Tầng"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Yêu",
    "Tầng",
    "i"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i"
  ],
  "bugs": [
    {
      "path": [
        2,
        3,
        2,
        0,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Yêu",
        1
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Yêu": 1,
    "Tầng": 4,
    "Khóa": 1,
    "list": "1,2,1,2",
    "say": "Tầng 4",
    "x": -20,
    "startX": -20
  },
  "hint": "Không đổi màu:Đổi phép lật màu thành luôn đặt 1.",
  "positions": [
    [
      -20,
      10
    ],
    [
      90,
      20
    ],
    [
      -80,
      -40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70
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
    "guide": "Bấm Ếch. Màu yêu cầu bắt đầu bằng 1 và đổi sang màu kia ngay sau mỗi lần nhặt đúng. Tầng là số lần nhặt đúng.",
    "call": "Chuỗi xen màu quyết định tầng tới",
    "alt": 4
  }
});
